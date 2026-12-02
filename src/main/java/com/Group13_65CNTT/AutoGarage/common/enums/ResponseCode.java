package com.Group13_65CNTT.AutoGarage.common.enums;

import lombok.Getter;
import lombok.RequiredArgsConstructor;

import org.springframework.http.HttpStatus;

@Getter
@RequiredArgsConstructor
public enum ResponseCode {
    SUCCESS(1000, "Success", HttpStatus.OK),
    CREATED(1001, "Created", HttpStatus.CREATED),
    UPDATED(1002, "Updated", HttpStatus.OK),
    DELETED(1003, "Deleted", HttpStatus.OK),
    VALIDATION_ERROR(2001, "Request validation failed", HttpStatus.BAD_REQUEST),
    RESOURCE_NOT_FOUND(2002, "Resource not found", HttpStatus.NOT_FOUND),
    DUPLICATE_RESOURCE(
            2003,
            "Resource already exists or conflicts with an earlier request",
            HttpStatus.CONFLICT),
    BAD_REQUEST(2004, "Request fields or JSON are invalid", HttpStatus.BAD_REQUEST),
    STALE_USER_VERSION(2005, "Account was modified; reload before updating", HttpStatus.CONFLICT),
    LAST_ADMIN(
            2006,
            "The last active administrator cannot be disabled or demoted",
            HttpStatus.CONFLICT),
    INVALID_PASSWORD(
            2007,
            "Password does not satisfy the configured password policy",
            HttpStatus.BAD_REQUEST),
    METHOD_NOT_ALLOWED(2008, "HTTP method is not supported", HttpStatus.METHOD_NOT_ALLOWED),
    UNSUPPORTED_MEDIA_TYPE(
            2009, "Content type is not supported", HttpStatus.UNSUPPORTED_MEDIA_TYPE),
    CONCURRENT_MODIFICATION(
            2010, "Resource is being modified; retry the request", HttpStatus.CONFLICT),
    NOT_ACCEPTABLE(2011, "Requested response format is not supported", HttpStatus.NOT_ACCEPTABLE),
    BOOTSTRAP_ACCOUNT_CONFLICT(
            2012,
            "Configured bootstrap account is not an active administrator",
            HttpStatus.CONFLICT),
    UPLOAD_TOO_LARGE(2013, "Upload exceeds the configured size limit", HttpStatus.PAYLOAD_TOO_LARGE),
    CUSTOMER_PHONE_DUPLICATE(
            2014, "Phone number already belongs to another customer", HttpStatus.CONFLICT),
    VEHICLE_PLATE_DUPLICATE(2015, "License plate already exists", HttpStatus.CONFLICT),
    BOOKING_CUSTOMER_SOURCE_INVALID(
            2016, "Provide exactly one of customerId or newCustomer", HttpStatus.BAD_REQUEST),
    BOOKING_VEHICLE_SOURCE_INVALID(
            2017, "Provide exactly one of vehicleId or newVehicle", HttpStatus.BAD_REQUEST),
    BOOKING_VEHICLE_OWNER_MISMATCH(
            2018, "Vehicle does not belong to the selected customer", HttpStatus.BAD_REQUEST),
    BAY_UNAVAILABLE(
            2019, "Service bay is already reserved for the requested period", HttpStatus.CONFLICT),
    QC_INSPECTOR_NOT_ASSIGNED(
            2020, "Repair order has no active QC inspector assigned", HttpStatus.CONFLICT),
    QC_INSPECTOR_INVALID(
            2021, "Assigned QC inspector cannot perform this inspection", HttpStatus.CONFLICT),
    HANDOVER_BLOCKED(
            2022, "Handover is not allowed in the current state", HttpStatus.CONFLICT),
    INVOICE_BLOCKED(
            2023, "Invoice cannot be issued in the current state", HttpStatus.CONFLICT),
    INVENTORY_ISSUE_BLOCKED(
            2024, "Stock cannot be issued in the current state", HttpStatus.CONFLICT),
    PAYMENT_BLOCKED(
            2025, "Payment cannot be recorded in the current state", HttpStatus.CONFLICT),
    WORK_START_BLOCKED(
            2026, "Work cannot be started in the current state", HttpStatus.CONFLICT),
    WARRANTY_BLOCKED(
            2027, "Warranty cannot be changed in the current state", HttpStatus.CONFLICT),
    PARTS_PENDING_ISSUE(
            2028, "Reserved parts of the order have not been issued", HttpStatus.CONFLICT),
    PAYMENT_QR_NOT_CONFIGURED(
            2029, "The VietQR receiving account is not configured", HttpStatus.CONFLICT),
    UNAUTHORIZED(3001, "A valid bearer token is required", HttpStatus.UNAUTHORIZED),
    FORBIDDEN(3002, "You do not have permission for this operation", HttpStatus.FORBIDDEN),
    INVALID_TOKEN(3003, "A valid bearer token is required", HttpStatus.UNAUTHORIZED),
    BAD_CREDENTIALS(3005, "Invalid username/email or password", HttpStatus.UNAUTHORIZED),
    INTERNAL_SERVER_ERROR(4001, "Unable to complete the request", HttpStatus.INTERNAL_SERVER_ERROR),
    AUTHENTICATION_UNAVAILABLE(
            4002, "Authentication service is unavailable", HttpStatus.SERVICE_UNAVAILABLE),
    SERVICE_UNAVAILABLE(4003, "Service is temporarily unavailable", HttpStatus.SERVICE_UNAVAILABLE),
    NOTIFICATION_DELIVERY_UNAVAILABLE(
            4004, "Notification provider is unavailable", HttpStatus.SERVICE_UNAVAILABLE);

    private final int code;
    private final String message;
    private final HttpStatus httpStatus;
}
