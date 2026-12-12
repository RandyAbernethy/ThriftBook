#pragma once

#include <thrift/TProcessor.h>

#include <cstdint>
#include <iostream>
#include <memory>

class ProcessorEvents : public apache::thrift::TProcessorEventHandler {
public:
    void* getContext(const char* method, void*) override {
        auto call = std::make_unique<Call>(Call{++last_id_});
        trace(*call, method, "getContext");
        return call.release();
    }

    void preRead(void* ctx, const char* method) override {
        trace(context(ctx), method, "preRead");
    }

    void postRead(void* ctx, const char* method, std::uint32_t) override {
        trace(context(ctx), method, "postRead");
    }

    void preWrite(void* ctx, const char* method) override {
        trace(context(ctx), method, "preWrite");
    }

    void postWrite(void* ctx, const char* method, std::uint32_t) override {
        trace(context(ctx), method, "postWrite");
    }

    void handlerError(void* ctx, const char* method) override {
        trace(context(ctx), method, "handlerError");
    }

    void freeContext(void* ctx, const char* method) override {
        std::unique_ptr<Call> call(static_cast<Call*>(ctx));
        trace(*call, method, "freeContext");
    }

private:
    struct Call {
        unsigned id;
    };

    static const Call& context(const void* ctx) {
        return *static_cast<const Call*>(ctx);
    }

    static void trace(const Call& call, const char* method, const char* event) {
        std::cout << "[processor] " << call.id << ' ' << method << ' '
                  << event << std::endl;
    }

    unsigned last_id_ = 0;
};
