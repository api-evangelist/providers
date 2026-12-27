---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 102
  human_in_the_loop: 1
  name: 1Kosmos Agentic Access
  operation_count: 162
  slug: 1kosmos-agentic-access
  summary_line: 162 operations · 102 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://blockid-trial.1kosmos.net
  baseurl_source: declared
  description: The OTP API from 1Kosmos — 3 operation(s) for otp.
  name: 1Kosmos OTP API
  phrasing_intents:
  - id: verifyOTPCode_1
    intent: Verify a T/OTP code
    question: How do I confirm a T/OTP code a user typed in?
  - id: unlockOTP
    intent: Force unlock a user's OTP
    question: How do I unlock a user's OTP so they can try again?
  - id: generateNewOTPCode_1
    intent: Request a new OTP code
    question: How do I request a fresh one-time code for a user?
  - id: otpviasms
    intent: Send an OTP by SMS
    question: How do I send a one-time code to a user's phone number?
  - id: otpviaemail
    intent: Send an email OTP to a user
    question: How do I send a one-time password by email to an identity?
  phrasing_ops: 5
  slug: 1kosmos-otp-api
- baseURL: https://blockid-trial.1kosmos.net
  baseurl_source: declared
  description: The ACR APIs API from 1Kosmos — 4 operation(s) for acr apis.
  name: 1Kosmos ACR APIs API
  phrasing_intents:
  - id: createCode_1
    intent: Create an access code for a community
    question: How do I generate a new access code for a community?
  - id: redeemCode
    intent: Redeem an access code
    question: How do I redeem an access code for a user?
  - id: accesscodeList
    intent: List access codes for a community
    question: Which access codes have been issued in a community?
  - id: code
    intent: Get an access code
    question: What are the details of a single access code?
  - id: deleteRedeemedCode
    intent: Delete a redeemed access code
    question: How do I remove an access code that has already been redeemed?
  phrasing_ops: 5
  slug: 1kosmos-acr-apis-api
- baseURL: https://blockid-trial.1kosmos.net
  baseurl_source: declared
  description: The acr-controller API from 1Kosmos — 1 operation(s) for acr-controller.
  name: 1Kosmos Acr Controller API
  phrasing_intents:
  - id: status
    intent: Check the status of a community
    question: Is a particular community's ACR status available?
  phrasing_ops: 1
  slug: 1kosmos-acr-controller-api
- baseURL: https://blockid-trial.1kosmos.net
  baseurl_source: declared
  description: The ACR-OTP (deprecated) API from 1Kosmos — 1 operation(s) for acr-otp (deprecated).
  name: 1Kosmos ACR-OTP (deprecated) API
  phrasing_intents:
  - id: sendOtp
    intent: Send an OTP to a community user
    question: How do I send a one-time passcode to a user in a community?
  phrasing_ops: 1
  slug: 1kosmos-acr-otp-deprecated-api
- baseURL: https://blockid-trial.1kosmos.net
  baseurl_source: declared
  description: The Alpha API from 1Kosmos — 1 operation(s) for alpha.
  name: 1Kosmos Alpha API
  phrasing_intents:
  - id: alpha
    intent: Create an Alpha record
    question: How do I create an Alpha record for a community?
  phrasing_ops: 1
  slug: 1kosmos-alpha-api
- baseURL: https://blockid-trial.1kosmos.net
  baseurl_source: declared
  conformant_ops: 0
  description: The Android API API from 1Kosmos — 1 operation(s) for android api.
  name: 1Kosmos Android API
  phrasing_intents:
  - id: androidAssociationFile
    intent: Get the Android app association file
    question: How does an Android app prove it is associated with my 1Kosmos app?
  phrasing_ops: 1
  slug: 1kosmos-android-api-api
- baseURL: https://blockid-trial.1kosmos.net
  baseurl_source: declared
  description: The api-controller API from 1Kosmos — 1 operation(s) for api-controller.
  name: 1Kosmos API Controller API
  phrasing_intents:
  - id: refreshCache
    intent: Refresh the admin console cache
    question: How do I clear the admin console cache?
  phrasing_ops: 1
  slug: 1kosmos-api-controller-api
- baseURL: https://blockid-trial.1kosmos.net
  baseurl_source: declared
  description: The api-r-1-controller API from 1Kosmos — 2 operation(s) for api-r-1-controller.
  name: 1Kosmos API R 1 Controller API
  phrasing_intents:
  - id: getIalForUserV2
    intent: Get a user's identity level for a community
    question: What identity assurance level does a user have in my community?
  - id: getIalForUser
    intent: Get a user's IAL for identity proofing
    question: What identity proofing level does a user have in a community?
  phrasing_ops: 2
  slug: 1kosmos-api-r-1-controller-api
- baseURL: https://blockid-trial.1kosmos.net
  baseurl_source: declared
  description: The Apple API API from 1Kosmos — 1 operation(s) for apple api.
  name: 1Kosmos Apple API
  phrasing_intents:
  - id: appleAssociationFile
    intent: Get the Apple association file
    question: Where is the Apple App Site Association file for my app?
  phrasing_ops: 1
  slug: 1kosmos-apple-api-api
- baseURL: https://blockid-trial.1kosmos.net
  baseurl_source: declared
  description: The Athena - AccessCodes API from 1Kosmos — 3 operation(s) for athena - accesscodes.
  name: 1Kosmos Athena - AccessCodes API
  phrasing_intents:
  - id: createCode
    intent: Create an Athena onboarding invite code
    question: How do I invite a new user to my community with an Athena onboarding link?
  - id: resendInvite
    intent: Resend an onboarding invite
    question: How do I resend the magic link to a user who hasn't redeemed their invite?
  - id: deleteRedeemedCode_1
    intent: Delete an onboarding invite
    question: How do I remove an onboarding invite that was already redeemed?
  phrasing_ops: 3
  slug: 1kosmos-athena-accesscodes-api
- baseURL: https://blockid-trial.1kosmos.net
  baseurl_source: declared
  description: The claims-api-controller API from 1Kosmos — 6 operation(s) for claims-api-controller.
  name: 1Kosmos Claims API Controller API
  phrasing_intents:
  - id: addDocumentToCredential
    intent: Add a document to a credential
    question: How do I attach a file to an existing credential?
  - id: createNewCredentials_1
    intent: Create a new credential
    question: How do I issue a brand-new credential to a user?
  - id: updateDocumentInCredential
    intent: Update a credential's document
    question: How do I change the details of a document already in a credential?
  - id: getDocumentForClaim
    intent: Get a credential document by hash
    question: How do I fetch a specific document from a credential using its hash?
  - id: getCredentialsForUserByUserId
    intent: List a user's credentials
    question: Which credentials are issued to a particular user?
  - id: deploySmartContract
    intent: Deploy a smart contract for credentials
    question: How do I deploy the smart contract that backs credentials?
  - id: deleteDocumentFromCredential
    intent: Remove a document from a credential
    question: How do I remove a document from a credential?
  phrasing_ops: 7
  slug: 1kosmos-claims-api-controller-api
- baseURL: https://blockid-trial.1kosmos.net
  baseurl_source: declared
  description: The CompareFaces API from 1Kosmos — 1 operation(s) for comparefaces.
  name: 1Kosmos Compare Faces API
  phrasing_intents:
  - id: compareFaces
    intent: Compare two faces for identity
    question: Can I check whether two photos show the same person?
  phrasing_ops: 1
  slug: 1kosmos-comparefaces-api
- baseURL: https://blockid-trial.1kosmos.net
  baseurl_source: declared
  description: The Core Info API from 1Kosmos — 7 operation(s) for core info.
  name: 1Kosmos Core Info API
  phrasing_intents:
  - id: authorizeByServiceKey
    intent: Authorize a service key
    question: How do I authorize a service key with a system license?
  - id: fetchServiceKeys
    intent: List available service keys
    question: Which service keys are available for my system license?
  - id: fetchLedgerInfo
    intent: Get ledger configuration
    question: What ledger configuration is set up for my system?
  - id: installProduct
    intent: Install the product for a new tenant
    question: How do I install the product for a new tenant?
  - id: createCommunity
    intent: Create a community
    question: How do I create a new community?
  - id: fetchAnalyticsInfo
    intent: Get analytics configuration
    question: What analytics configuration is set up for my system?
  - id: deleteServiceKey
    intent: Reset a service key
    question: How do I reset a service key so it gets a new value?
  phrasing_ops: 7
  slug: 1kosmos-core-info-api
- baseURL: https://blockid-trial.1kosmos.net
  baseurl_source: declared
  description: The Country API from 1Kosmos — 3 operation(s) for country.
  name: 1Kosmos Country API
  phrasing_intents:
  - id: countryfield
    intent: Create a country field
    question: How do I create a new country field in a community?
  - id: countryname
    intent: Create a country name
    question: How do I create a country name for a country field?
  - id: allcountries
    intent: List all countries
    question: Which countries are configured in a community?
  phrasing_ops: 3
  slug: 1kosmos-country-api
- baseURL: https://blockid-trial.1kosmos.net
  baseurl_source: declared
  description: The Cred APIs API from 1Kosmos — 1 operation(s) for cred apis.
  name: 1Kosmos Cred APIs API
  phrasing_intents:
  - id: createNewCredentials
    intent: Create a credential
    question: How do I issue a new credential to a user?
  phrasing_ops: 1
  slug: 1kosmos-cred-apis-api
- baseURL: https://blockid-trial.1kosmos.net
  baseurl_source: declared
  description: The Decrypt API from 1Kosmos — 1 operation(s) for decrypt.
  name: 1Kosmos Decrypt API
  phrasing_intents:
  - id: decrypt_1
    intent: Decrypt data sent to the admin console
    question: How do I decrypt data sent from the admin console?
  phrasing_ops: 1
  slug: 1kosmos-decrypt-api
- baseURL: https://blockid-trial.1kosmos.net
  baseurl_source: declared
  description: The Device API from 1Kosmos — 2 operation(s) for device.
  name: 1Kosmos Device API
  phrasing_intents:
  - id: updateDeviceByDID
    intent: Update a device's push ID
    question: How do I register a push ID for a device?
  - id: patchDevice
    intent: Rename a device
    question: How do I rename a device?
  phrasing_ops: 2
  slug: 1kosmos-device-api
- baseURL: https://blockid-trial.1kosmos.net
  baseurl_source: declared
  description: The ECDS-HELPER API from 1Kosmos — 1 operation(s) for ecds-helper.
  name: 1Kosmos ECDS HELPER API
  phrasing_intents:
  - id: encryptDecrypt
    intent: Encrypt or decrypt data for a community
    question: How do I encrypt a message for a community using a public key?
  phrasing_ops: 1
  slug: 1kosmos-ecds-helper-api
- baseURL: https://blockid-trial.1kosmos.net
  baseurl_source: declared
  description: The Encrypt API from 1Kosmos — 1 operation(s) for encrypt.
  name: 1Kosmos Encrypt API
  phrasing_intents:
  - id: encrypt_1
    intent: Encrypt data for a user
    question: How do I encrypt a user's data with a public key?
  phrasing_ops: 1
  slug: 1kosmos-encrypt-api
- baseURL: https://blockid-trial.1kosmos.net
  baseurl_source: declared
  description: The Encrypt/Decrypt API from 1Kosmos — 2 operation(s) for encrypt/decrypt.
  name: 1Kosmos Encrypt/Decrypt API
  phrasing_intents:
  - id: encrypt
    intent: Encrypt data for a community
    question: How do I encrypt a user's data before sending it to a community?
  - id: decrypt
    intent: Decrypt data from a community
    question: How do I decrypt data received from a community?
  phrasing_ops: 2
  slug: 1kosmos-encrypt-decrypt-api
- baseURL: https://blockid-trial.1kosmos.net
  baseurl_source: declared
  description: The Encryptios API from 1Kosmos — 1 operation(s) for encryptios.
  name: 1Kosmos Encryptios API
  phrasing_intents:
  - id: encryptios
    intent: Encrypt a message with a public key
    question: How do I encrypt a message for a client using their public key?
  phrasing_ops: 1
  slug: 1kosmos-encryptios-api
- baseURL: https://blockid-trial.1kosmos.net
  baseurl_source: declared
  conformant_ops: 0
  description: The Environment API from 1Kosmos — 1 operation(s) for environment.
  name: 1Kosmos Environment API
  phrasing_intents:
  - id: getEnvironments
    intent: Get the current environment details
    question: Which environment is my application running in?
  phrasing_ops: 1
  slug: 1kosmos-environment-api
- baseURL: https://blockid-trial.1kosmos.net
  baseurl_source: declared
  description: The error-handling-controller API from 1Kosmos — 1 operation(s) for error-handling-controller.
  name: 1Kosmos Error Handling Controller API
  phrasing_intents:
  - id: handleError
    intent: Handle an error with a GET request
    question: How do I report an error using a GET request to the error endpoint?
  - id: handleError_2
    intent: Handle an error with a PUT request
    question: Can I update an error record with a PUT request?
  - id: handleError_1
    intent: Report an error with a POST request
    question: How do I post an error report to the error endpoint?
  - id: handleError_3
    intent: Delete an error record with DELETE
    question: Can I delete an error record with a DELETE request?
  - id: handleError_6
    intent: Check allowed methods for the error endpoint
    question: Which HTTP methods does the error endpoint accept?
  - id: handleError_5
    intent: Check an error record with HEAD
    question: Can I check whether an error record exists with a HEAD request?
  - id: handleError_4
    intent: Patch an error record with PATCH
    question: Can I partially update an error record with a PATCH request?
  phrasing_ops: 7
  slug: 1kosmos-error-handling-controller-api
- baseURL: https://blockid-trial.1kosmos.net
  baseurl_source: declared
  description: The Eth Transaction API API from 1Kosmos — 1 operation(s) for eth transaction api.
  name: 1Kosmos Eth Transaction API
  phrasing_intents:
  - id: setDataToEthereum
    intent: Schedule Ethereum transactions
    question: How do I schedule Ethereum transactions through the admin console?
  phrasing_ops: 1
  slug: 1kosmos-eth-transaction-api-api
- baseURL: https://blockid-trial.1kosmos.net
  baseurl_source: declared
  description: The Eula API from 1Kosmos — 3 operation(s) for eula.
  name: 1Kosmos Eula API
  phrasing_intents:
  - id: eula
    intent: Accept a community's EULA
    question: How do I accept the end user license agreement for a community?
  - id: displayEula
    intent: Open the EULA page
    question: Where is the end-user license agreement page?
  - id: eula_1
    intent: Fetch the EULA text
    question: How do I get the EULA text?
  phrasing_ops: 3
  slug: 1kosmos-eula-api
- baseURL: https://blockid-trial.1kosmos.net
  baseurl_source: declared
  description: The HardwareTokens API from 1Kosmos — 5 operation(s) for hardwaretokens.
  name: 1Kosmos Hardware Tokens API
  phrasing_intents:
  - id: importHardwareTokens_1
    intent: Import a batch of hardware tokens
    question: How do I load a list of hardware tokens into my community?
  - id: deleteHardwareTokens
    intent: Delete hardware tokens by serial number
    question: How do I remove hardware tokens from a community by their serial numbers?
  - id: reSync
    intent: Resync a hardware OTP token
    question: How do I resync an OTP token that stopped working?
  - id: importCsv
    intent: Import hardware tokens from a CSV file
    question: How do I bulk import hardware tokens from a CSV file?
  - id: fetchTokens
    intent: Search hardware tokens
    question: Which hardware tokens are assigned to a user?
  - id: patchHardwareToken
    intent: Update a hardware token
    question: Can I change the seed on an existing hardware token?
  phrasing_ops: 6
  slug: 1kosmos-hardwaretokens-api
- baseURL: https://blockid-trial.1kosmos.net
  baseurl_source: declared
  description: The Incoming Webhook API from 1Kosmos — 2 operation(s) for incoming webhook.
  name: 1Kosmos Incoming Webhook API
  phrasing_intents:
  - id: actionOnPwdLessRegistration
    intent: Handle a passwordless registration webhook
    question: What does the wallet_authenticator webhook send after a user registers with a passwordless authenticator?
  - id: verifyPhoneNumber
    intent: Verify a phone number via a webhook
    question: How does a user's phone number get verified through an incoming webhook?
  phrasing_ops: 2
  slug: 1kosmos-incoming-webhook-api
- baseURL: https://blockid-trial.1kosmos.net
  baseurl_source: declared
  conformant_ops: 0
  description: The index-controller API from 1Kosmos — 2 operation(s) for index-controller.
  name: 1Kosmos Index Controller API
  phrasing_intents:
  - id: getPublicKeys
    intent: Get the public keys for license verification
    question: Where do I get the public keys needed to verify a license key?
  - id: health
    intent: Check the service health
    question: Is the license verification service up?
  phrasing_ops: 2
  slug: 1kosmos-index-controller-api
- baseURL: https://blockid-trial.1kosmos.net
  baseurl_source: declared
  description: The Integration with CaaS API from 1Kosmos — 1 operation(s) for integration with caas.
  name: 1Kosmos Integration with CaaS API
  phrasing_intents:
  - id: saveConfigInCaaS
    intent: Save a community's document verification config
    question: How do I turn on auto document verification for a community?
  phrasing_ops: 1
  slug: 1kosmos-integration-with-caas-api
- baseURL: https://blockid-trial.1kosmos.net
  baseurl_source: declared
  description: The Ipfs API from 1Kosmos — 1 operation(s) for ipfs.
  name: 1Kosmos Ipfs API
  phrasing_intents:
  - id: ipfs
    intent: Read data for an IPFS hash
    question: How do I fetch the data stored at an IPFS hash for a community?
  - id: ipfs_2
    intent: Update data for an IPFS hash
    question: How do I overwrite the data at an IPFS hash?
  - id: ipfs_1
    intent: Create or replace data for an IPFS hash
    question: How do I POST data to an IPFS hash?
  - id: ipfs_3
    intent: Delete data for an IPFS hash
    question: How do I delete data stored at an IPFS hash?
  - id: ipfs_6
    intent: Get CORS options for an IPFS hash
    question: What CORS preflight options does an IPFS hash endpoint support?
  - id: ipfs_5
    intent: Check an IPFS hash exists
    question: Is there data at a given IPFS hash?
  - id: ipfs_4
    intent: Patch data for an IPFS hash
    question: How do I partially update the data at an IPFS hash?
  phrasing_ops: 7
  slug: 1kosmos-ipfs-api
- baseURL: https://blockid-trial.1kosmos.net
  baseurl_source: declared
  description: The License APIs API from 1Kosmos — 1 operation(s) for license apis.
  name: 1Kosmos License APIs API
  phrasing_intents:
  - id: licensecheck
    intent: Check a license key for a community
    question: Is a license key valid for a community?
  phrasing_ops: 1
  slug: 1kosmos-license-apis-api
- baseURL: https://blockid-trial.1kosmos.net
  baseurl_source: declared
  description: The LicenseChecks API from 1Kosmos — 2 operation(s) for licensechecks.
  name: 1Kosmos License Checks API
  phrasing_intents:
  - id: licensechecks
    intent: Check a license key for a community
    question: How do I verify that a license key is valid for my community?
  - id: licenseChecks
    intent: Check a license key (v1)
    question: Can I still check a license key against the older v1 endpoint?
  phrasing_ops: 2
  slug: 1kosmos-licensechecks-api
- baseURL: https://blockid-trial.1kosmos.net
  baseurl_source: declared
  description: The LocationLog API from 1Kosmos — 1 operation(s) for locationlog.
  name: 1Kosmos Location Log API
  phrasing_intents:
  - id: locationlog
    intent: Log a device location
    question: How do I record a device's location for a community?
  phrasing_ops: 1
  slug: 1kosmos-locationlog-api
- baseURL: https://blockid-trial.1kosmos.net
  baseurl_source: declared
  description: The Login API from 1Kosmos — 1 operation(s) for login.
  name: 1Kosmos Login API
  phrasing_intents:
  - id: login
    intent: Log in to the admin console
    question: How do I authenticate to the admin console with a public key and license key?
  phrasing_ops: 1
  slug: 1kosmos-login-api
- baseURL: https://blockid-trial.1kosmos.net
  baseurl_source: declared
  description: The Managed Wallets API from 1Kosmos — 2 operation(s) for managed wallets.
  name: 1Kosmos Managed Wallets API
  phrasing_intents:
  - id: fetchManagedWalletPublicInfo
    intent: Get public info for a managed wallet
    question: Can I fetch the public info of a managed wallet by its user URN?
  - id: createManagedWallet
    intent: Fetch or create a managed wallet
    question: How do I create a managed wallet protected by a user PIN or password?
  phrasing_ops: 2
  slug: 1kosmos-managed-wallets-api
- baseURL: https://blockid-trial.1kosmos.net
  baseurl_source: declared
  description: The Mobile Events API from 1Kosmos — 2 operation(s) for mobile events.
  name: 1Kosmos Mobile Events API
  phrasing_intents:
  - id: submitAuthDataForSession
    intent: Submit QR login data for a session
    question: How does a mobile app send its QR scan to complete a login session?
  - id: getAuthDataForSession
    intent: Get the QR login response for a session
    question: Has the QR login session been processed yet?
  phrasing_ops: 2
  slug: 1kosmos-mobile-events-api
- baseURL: https://blockid-trial.1kosmos.net
  baseurl_source: declared
  description: The MSG API from 1Kosmos — 1 operation(s) for msg.
  name: 1Kosmos MSG API
  phrasing_intents:
  - id: scheduleMessage
    intent: Request a scheduled message
    question: How do I schedule a text message to a phone number?
  phrasing_ops: 1
  slug: 1kosmos-msg-api
- baseURL: https://blockid-trial.1kosmos.net
  baseurl_source: declared
  description: The MSGGateway API from 1Kosmos — 4 operation(s) for msggateway.
  name: 1Kosmos MSG Gateway API
  phrasing_intents:
  - id: addNewGateway
    intent: Add a message gateway
    question: How do I add a new SMS or email gateway for my community?
  - id: updateGateway
    intent: Update a message gateway
    question: Can I change a gateway's username and password after it is created?
  - id: getGateways_1
    intent: List message gateways
    question: Which SMS gateways are active in my community?
  - id: removeGateway_1
    intent: Delete a message gateway
    question: How do I remove a message gateway I no longer use?
  phrasing_ops: 4
  slug: 1kosmos-msggateway-api
- baseURL: https://blockid-trial.1kosmos.net
  baseurl_source: declared
  description: The OTP APIs API from 1Kosmos — 2 operation(s) for otp apis.
  name: 1Kosmos OTP APIs API
  phrasing_intents:
  - id: verifyOTPCode_2
    intent: Verify an OTP code
    question: How do I check that a one-time password is valid?
  - id: requestOTPSend
    intent: Send an OTP
    question: How do I send a one-time password to a user?
  phrasing_ops: 2
  slug: 1kosmos-otp-apis-api
- baseURL: https://blockid-trial.1kosmos.net
  baseurl_source: declared
  description: The otpr-3-controller API from 1Kosmos — 2 operation(s) for otpr-3-controller.
  name: 1Kosmos Otpr 3 Controller API
  phrasing_intents:
  - id: verifyOTPCode
    intent: Verify an OTP code for a user
    question: How do I confirm the six-digit code a user typed into the app?
  - id: generateNewOTPCode
    intent: Generate a new OTP code
    question: How do I send a fresh one-time passcode to a user?
  phrasing_ops: 2
  slug: 1kosmos-otpr-3-controller-api
- baseURL: https://blockid-trial.1kosmos.net
  baseurl_source: declared
  conformant_ops: 0
  description: The passkey-branding-controller API from 1Kosmos — 6 operation(s) for passkey-branding-controller.
  name: 1Kosmos Passkey Branding Controller API
  phrasing_intents:
  - id: manifestJson
    intent: Get the passkey branding manifest
    question: Where is the passkey branding manifest file?
  - id: iconBySize
    intent: Get the branding icon of a given size
    question: How do I get the branding icon in a specific size?
  - id: faviconIco
    intent: Get the branding favicon.ico
    question: Where is the favicon.ico for passkey branding?
  - id: favicon32
    intent: Get the 32x32 passkey branding favicon
    question: Where do I get the 32x32 PNG favicon for passkey branding?
  - id: appleTouchIcon
    intent: Get the Apple touch icon
    question: Where is the Apple touch icon for passkey branding?
  - id: appleTouchIconBySize
    intent: Get the Apple touch icon of a given size
    question: How do I get a larger Apple touch icon for passkey branding?
  phrasing_ops: 6
  slug: 1kosmos-passkey-branding-controller-api
- baseURL: https://blockid-trial.1kosmos.net
  baseurl_source: declared
  description: The Public Keys APIs API from 1Kosmos — 1 operation(s) for public keys apis.
  name: 1Kosmos Public Keys APIs API
  phrasing_intents:
  - id: fetchPublicKeys
    intent: Get a community's public keys
    question: Where do I get the public keys for a community?
  phrasing_ops: 1
  slug: 1kosmos-public-keys-apis-api
- baseURL: https://blockid-trial.1kosmos.net
  baseurl_source: declared
  description: The PublicKey API from 1Kosmos — 2 operation(s) for publickey.
  name: 1Kosmos Public Key API
  phrasing_intents:
  - id: publickey_1
    intent: Register a public key with the server
    question: How do I register a public key with the 1Kosmos server?
  - id: publickey
    intent: Get the server public key for a community
    question: What public key does the server use for a given community?
  phrasing_ops: 2
  slug: 1kosmos-publickey-api
- baseURL: https://blockid-trial.1kosmos.net
  baseurl_source: declared
  description: The push-notification-v-4-controller API from 1Kosmos — 1 operation(s) for push-notification-v-4-controller.
  name: 1Kosmos Push Notification V 4 Controller API
  phrasing_intents:
  - id: pushnotification
    intent: Send a push notification to a community
    question: How do I push a notification to a community's users?
  phrasing_ops: 1
  slug: 1kosmos-push-notification-v-4-controller-api
- baseURL: https://blockid-trial.1kosmos.net
  baseurl_source: declared
  description: The PushNotification API from 1Kosmos — 1 operation(s) for pushnotification.
  name: 1Kosmos Push Notification API
  phrasing_intents:
  - id: pushnotification_1
    intent: Send a push notification to a community
    question: How do I send a push notification to a community's users?
  phrasing_ops: 1
  slug: 1kosmos-pushnotification-api
- baseURL: https://blockid-trial.1kosmos.net
  baseurl_source: declared
  description: The Pwdreset API from 1Kosmos — 1 operation(s) for pwdreset.
  name: 1Kosmos Pwdreset API
  phrasing_intents:
  - id: pwdreset
    intent: Send a password reset to a user
    question: How do I send a password reset link to a user in my community?
  phrasing_ops: 1
  slug: 1kosmos-pwdreset-api
- baseURL: https://blockid-trial.1kosmos.net
  baseurl_source: declared
  description: The Register/Restore API from 1Kosmos — 2 operation(s) for register/restore.
  name: 1Kosmos Register/Restore API
  phrasing_intents:
  - id: restore
    intent: Restore a user's account
    question: How do I restore a user's account after they lost access?
  - id: register
    intent: Register a user with a file
    question: How do I register a new user with a file?
  phrasing_ops: 2
  slug: 1kosmos-register-restore-api
- baseURL: https://blockid-trial.1kosmos.net
  baseurl_source: declared
  description: The RegisterDidObject API from 1Kosmos — 1 operation(s) for registerdidobject.
  name: 1Kosmos Register Did Object API
  phrasing_intents:
  - id: registerDidObject
    intent: Register a DID object
    question: How do I register a DID object for a user?
  phrasing_ops: 1
  slug: 1kosmos-registerdidobject-api
- baseURL: https://blockid-trial.1kosmos.net
  baseurl_source: declared
  description: The Scep API from 1Kosmos — 1 operation(s) for scep.
  name: 1Kosmos Scep API
  phrasing_intents:
  - id: scep
    intent: Enroll a device with SCEP
    question: How do I enroll a new device with SCEP for a community?
  phrasing_ops: 1
  slug: 1kosmos-scep-api
- baseURL: https://blockid-trial.1kosmos.net
  baseurl_source: declared
  description: The SCEP Creds API from 1Kosmos — 2 operation(s) for scep creds.
  name: 1Kosmos SCEP Creds API
  phrasing_intents:
  - id: scepRequest
    intent: Request an SCEP certificate for a community
    question: How do I request an SCEP certificate for a community?
  - id: scepCheck
    intent: Check an SCEP certificate
    question: Can I check whether an SCEP certificate is valid?
  phrasing_ops: 2
  slug: 1kosmos-scep-creds-api
- baseURL: https://blockid-trial.1kosmos.net
  baseurl_source: declared
  conformant_ops: 0
  description: The Service Directory API from 1Kosmos — 1 operation(s) for service directory.
  name: 1Kosmos Service Directory API
  phrasing_intents:
  - id: getSD
    intent: Fetch the service directory
    question: Where can I get the service directory for my app?
  phrasing_ops: 1
  slug: 1kosmos-service-directory-api
- baseURL: https://blockid-trial.1kosmos.net
  baseurl_source: declared
  description: The Software Version Check API from 1Kosmos — 1 operation(s) for software version check.
  name: 1Kosmos Software Version Check API
  phrasing_intents:
  - id: checkAppVersion
    intent: Check the software version for a community app
    question: Which version of the app is running on my community?
  phrasing_ops: 1
  slug: 1kosmos-software-version-check-api
- baseURL: https://blockid-trial.1kosmos.net
  baseurl_source: declared
  description: The TEMP.. DELETE ME API from 1Kosmos — 1 operation(s) for temp.. delete me.
  name: 1Kosmos TEMP.. DELETE ME API
  phrasing_intents:
  - id: getTmpResource
    intent: Get a temporary resource
    question: How do I fetch a temporary resource for a community?
  phrasing_ops: 1
  slug: 1kosmos-temp-delete-me-api
- baseURL: https://blockid-trial.1kosmos.net
  baseurl_source: declared
  description: The Tenant/Community API from 1Kosmos — 4 operation(s) for tenant/community.
  name: 1Kosmos Tenant/Community API
  phrasing_intents:
  - id: updateOtpConfig
    intent: Set the OTP validity window for a community
    question: How do I change how long a one-time passcode stays valid for a community?
  - id: fetchOtpConfig
    intent: Get a community's OTP validity window
    question: What OTP timeskew is currently set for a community?
  - id: updateTenantAndCommunity
    intent: Update a community's logo, limits and persona display
    question: How do I change a community's logo or the number of people per account?
  - id: tenantAndCommunity
    intent: Get a tenant's and community's information
    question: What information is stored for a tenant and its community?
  phrasing_ops: 4
  slug: 1kosmos-tenant-community-api
- baseURL: https://blockid-trial.1kosmos.net
  baseurl_source: declared
  description: The User Linking API from 1Kosmos — 3 operation(s) for user linking.
  name: 1Kosmos User Linking API
  phrasing_intents:
  - id: unlinkuserByUserId
    intent: Unlink a user's person IDs by user ID
    question: How do I unlink every person ID attached to a user ID?
  - id: unlinkuser
    intent: Unlink a user by their DID
    question: How do I unlink a user from their person ID using the user's DID?
  - id: linkuser
    intent: Link a user to their person ID by DID
    question: How do I link a user to their person ID using the user's DID?
  phrasing_ops: 3
  slug: 1kosmos-user-linking-api
- baseURL: https://blockid-trial.1kosmos.net
  baseurl_source: declared
  description: The User Profile API from 1Kosmos — 8 operation(s) for user profile.
  name: 1Kosmos User Profile API
  phrasing_intents:
  - id: getProfileImage
    intent: Get a user's profile image
    question: How do I fetch the profile image of a user in my community?
  - id: saveProfileImage
    intent: Save a user's profile image
    question: How do I upload a new profile photo for a user?
  - id: deleteProfileImage
    intent: Delete a user's profile image
    question: How do I remove a user's profile photo?
  - id: getUserInfoAndFetchUser
    intent: Fetch linking details for a user
    question: How do I get the latest linking details for a person ID?
  - id: fetchLoginOptions
    intent: List a user's enrolled login options
    question: Which login options are enrolled for a user?
  - id: validateUserInfo
    intent: Authenticate a community user
    question: How does the community verify a user's identity?
  - id: getUserIDInfo
    intent: Get linking details for a user ID
    question: How do I retrieve the linking record for a user ID?
  - id: getUserDetails
    intent: Get all linking records for a user ID
    question: How do I see every linking record for a user ID?
  phrasing_ops: 10
  slug: 1kosmos-user-profile-api
- baseURL: https://blockid-trial.1kosmos.net
  baseurl_source: declared
  description: The UserDocs APIs API from 1Kosmos — 5 operation(s) for userdocs apis.
  name: 1Kosmos UserDocs APIs API
  phrasing_intents:
  - id: getUserDocuments
    intent: List a user's documents
    question: Which documents have been submitted by a user?
  - id: addUserDocument
    intent: Store a document for a user
    question: How do I store a new document for a user?
  - id: unregisterDocument
    intent: Remove a document from a user
    question: How do I remove a stored document from a user?
  - id: getUserKycHash
    intent: Get a user's KYC hash
    question: What KYC hash is stored for a user?
  - id: getUserDocs
    intent: Fetch a user's documents
    question: How do I fetch a user's documents by type?
  - id: getUserIalForMultipleDids
    intent: Get IALs for several users
    question: What identity assurance levels do several users have?
  - id: getUserIal
    intent: Get a user's identity assurance level
    question: What identity assurance level has been assigned to a user?
  phrasing_ops: 7
  slug: 1kosmos-userdocs-apis-api
- baseURL: https://blockid-trial.1kosmos.net
  baseurl_source: declared
  description: The UserHardwareTokens API from 1Kosmos — 3 operation(s) for userhardwaretokens.
  name: 1Kosmos User Hardware Tokens API
  phrasing_intents:
  - id: importHardwareTokens
    intent: Bulk import hardware tokens for users
    question: How do I bulk load hardware tokens for users into the system?
  - id: deleteUserHardwareTokens
    intent: Delete hardware tokens for users
    question: How do I remove hardware tokens from users in a community?
  - id: importUserHardwareTokensCsv
    intent: Import hardware tokens from a CSV file
    question: How do I import hardware tokens from a CSV file?
  - id: fetchUserHardwareTokens
    intent: Search hardware tokens for users
    question: How do I find hardware tokens assigned to users?
  phrasing_ops: 4
  slug: 1kosmos-userhardwaretokens-api
- baseURL: https://blockid-trial.1kosmos.net
  baseurl_source: declared
  description: The V2 Verizon Migration Api API from 1Kosmos — 1 operation(s) for v2 verizon migration api.
  name: 1Kosmos V2 Verizon Migration API
  phrasing_intents:
  - id: migrateTo2k
    intent: Migrate a user to the 2k platform
    question: How do I migrate a user from the legacy platform to 2k?
  phrasing_ops: 1
  slug: 1kosmos-v2-verizon-migration-api-api
- baseURL: https://blockid-trial.1kosmos.net
  baseurl_source: declared
  description: 'The Verification of Document : Agent API from 1Kosmos — 2 operation(s) for verification of document : agent.'
  name: '1Kosmos Verification of Document : Agent API'
  phrasing_intents:
  - id: verifyDocumentViaAgent
    intent: Submit a document for agent verification
    question: How do I get a submitted ID document verified by a human agent?
  - id: getDocumentStatus
    intent: Get a document verification result
    question: Has the agent finished verifying my submitted document?
  phrasing_ops: 2
  slug: 1kosmos-verification-of-document-agent-api
- baseURL: https://blockid-trial.1kosmos.net
  baseurl_source: declared
  description: 'The Verification of Document : Auto | Agent API from 1Kosmos — 1 operation(s) for verification of document : auto | agent.'
  name: '1Kosmos Verification of Document : Auto | Agent API'
  phrasing_intents:
  - id: verify
    intent: Auto-verify a user's submitted document
    question: Can I auto-verify a driver's license or passport a user submitted?
  phrasing_ops: 1
  slug: 1kosmos-verification-of-document-auto-agent-api
- baseURL: https://blockid-trial.1kosmos.net
  baseurl_source: declared
  conformant_ops: 0
  description: The Verified DID API API from 1Kosmos — 1 operation(s) for verified did api.
  name: 1Kosmos Verified DID API
  phrasing_intents:
  - id: verifiedDID
    intent: Get the Verified DID document
    question: Where is the Verified DID document for my app?
  phrasing_ops: 1
  slug: 1kosmos-verified-did-api-api
- baseURL: https://blockid-trial.1kosmos.net
  baseurl_source: declared
  conformant_ops: 0
  description: The Verified DID Config API API from 1Kosmos — 1 operation(s) for verified did config api.
  name: 1Kosmos Verified DID Config API
  phrasing_intents:
  - id: verifiedDIDConfig
    intent: Get the Verified DID configuration
    question: Where is the Verified DID configuration for my app?
  phrasing_ops: 1
  slug: 1kosmos-verified-did-config-api-api
- baseURL: https://blockid-trial.1kosmos.net
  baseurl_source: declared
  description: The Verify API from 1Kosmos — 1 operation(s) for verify.
  name: 1Kosmos Verify API
  phrasing_intents:
  - id: verifymelissa
    intent: Verify a user with Melissa
    question: How do I verify a user's identity with Melissa in my community?
  phrasing_ops: 1
  slug: 1kosmos-verify-api
- baseURL: https://blockid-trial.1kosmos.net
  baseurl_source: declared
  description: The Verify Credentials (deprecated) API from 1Kosmos — 1 operation(s) for verify credentials (deprecated).
  name: 1Kosmos Verify Credentials (deprecated) API
  phrasing_intents:
  - id: getCredentialForuser
    intent: Verify a user's credential
    question: Can I check whether a user's credential has been verified?
  phrasing_ops: 1
  slug: 1kosmos-verify-credentials-deprecated-api
- baseURL: https://blockid-trial.1kosmos.net
  baseurl_source: declared
  description: The Verify Document Scan API from 1Kosmos — 1 operation(s) for verify document scan.
  name: 1Kosmos Verify Document Scan API
  phrasing_intents:
  - id: verifyScan
    intent: Verify a document scan
    question: How do I verify a scanned document for a user?
  phrasing_ops: 1
  slug: 1kosmos-verify-document-scan-api
- baseURL: https://blockid-trial.1kosmos.net
  baseurl_source: declared
  description: The Verify RFID API from 1Kosmos — 1 operation(s) for verify rfid.
  name: 1Kosmos Verify RFID API
  phrasing_intents:
  - id: verifyRfid
    intent: Verify a user's RFID
    question: How do I verify a user's RFID card against their identity document?
  phrasing_ops: 1
  slug: 1kosmos-verify-rfid-api
- baseURL: https://blockid-trial.1kosmos.net
  baseurl_source: declared
  description: The Version API from 1Kosmos — 2 operation(s) for version.
  name: 1Kosmos Version API
  phrasing_intents:
  - id: iosVersion
    intent: Get the latest iOS app version
    question: What is the latest version of the 1Kosmos iOS app?
  - id: androidVersion
    intent: Get the latest Android app version
    question: What is the latest version of the 1Kosmos Android app?
  phrasing_ops: 2
  slug: 1kosmos-version-api
- baseURL: https://blockid-trial.1kosmos.net
  baseurl_source: declared
  description: The VersionStatus API from 1Kosmos — 1 operation(s) for versionstatus.
  name: 1Kosmos Version Status API
  phrasing_intents:
  - id: versionStatus
    intent: Check the version status of a community
    question: Is the current version of my community up to date?
  phrasing_ops: 1
  slug: 1kosmos-versionstatus-api
- baseURL: https://blockid-trial.1kosmos.net
  baseurl_source: declared
  description: The Webhook API from 1Kosmos — 3 operation(s) for webhook.
  name: 1Kosmos Webhook API
  phrasing_intents:
  - id: addNewWebhook
    intent: Create a webhook
    question: How do I register a new webhook to receive events?
  - id: getGateways
    intent: List webhooks
    question: Which webhooks are registered for my community?
  - id: removeGateway
    intent: Delete a webhook
    question: How do I stop a webhook from receiving events?
  phrasing_ops: 3
  slug: 1kosmos-webhook-api
- baseURL: https://blockid-trial.1kosmos.net
  baseurl_source: declared
  description: The webhooks-controller API from 1Kosmos — 1 operation(s) for webhooks-controller.
  name: 1Kosmos Webhooks Controller API
  phrasing_intents:
  - id: userIvrResponse
    intent: Record a user's IVR response
    question: How does a user's IVR response get recorded?
  phrasing_ops: 1
  slug: 1kosmos-webhooks-controller-api
artifact_total: 93
asyncapis:
- description: ''
  name: 1Kosmos Idverify Events
  slug: 1kosmos-idverify-events
collections:
- collection_type: open
  name: 1Kosmos BlockID Platform Access Code API
  slug: open-1kosmos-access-code-api
- collection_type: open
  name: 1Kosmos BlockID Platform IAL API
  slug: open-1kosmos-ial-api
- collection_type: open
  name: 1Kosmos BlockID Platform IAL2 API
  slug: open-1kosmos-ial2-api
- collection_type: open
  name: 1Kosmos BlockID Platform ID Verification API
  slug: open-1kosmos-id-verification-api
- collection_type: open
  name: 1Kosmos BlockID Platform OTP API
  slug: open-1kosmos-otp-api
- collection_type: open
  name: 1Kosmos BlockID Platform Reports API
  slug: open-1kosmos-reports-api
- collection_type: open
  name: 1Kosmos BlockID Platform Set up API
  slug: open-1kosmos-set-up-api
- collection_type: open
  name: 1Kosmos BlockID Platform User Management API
  slug: open-1kosmos-user-management-api
- collection_type: open
  name: 1Kosmos BlockID Platform Verifiable Credentials API
  slug: open-1kosmos-verifiable-credentials-api
- collection_type: open
  name: 1Kosmos BlockID Platform Workflow API API
  slug: open-1kosmos-workflow-api-api
common:
- group: other
  href: https://artifacts.apis.io/1kosmos/capabilities/1kosmos-capability-edges.yml
  title: 1Kosmos Business Capability Map
  type: CapabilityMap
  url: capabilities/1kosmos-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/1kosmos/mcp/1kosmos-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/1kosmos-mcp.yml
- group: company
  title: ''
  type: Website
  url: https://www.1kosmos.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.1kosmos.com/devportal
- group: docs
  title: ''
  type: Documentation
  url: https://docs.1kosmos.com/productdocs/
- group: docs
  title: ''
  type: APIReference
  url: https://documenter.getpostman.com/view/50203634/2sB3dHWZ1n
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.1kosmos.com/devportal/docs/
- group: build
  title: ''
  type: Postman
  url: https://documenter.getpostman.com/view/50203634/2sB3dHWZ1n
- group: start
  title: ''
  type: SignUp
  url: https://developer.1kosmos.com/devportal/register/
- group: start
  title: ''
  type: Login
  url: https://developer.1kosmos.com/devportal/login/
- group: operate
  title: ''
  type: Support
  url: https://www.1kosmos.com/support
- group: company
  title: ''
  type: Blog
  url: https://www.1kosmos.com/resources/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/1Kosmos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.1kosmos.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.1kosmos.com/
- group: auth
  title: ''
  type: Compliance
  url: https://www.1kosmos.com/compliance
- group: start
  href: https://artifacts.apis.io/1kosmos/sandbox/1kosmos-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/1kosmos-sandbox.yml
- group: build
  href: https://artifacts.apis.io/1kosmos/packages/1kosmos-packages.yml
  title: ''
  type: Packages
  url: packages/1kosmos-packages.yml
- group: build
  href: https://artifacts.apis.io/1kosmos/packages/1kosmos-packages.yml
  title: ''
  type: SDKs
  url: packages/1kosmos-packages.yml
- group: auth
  href: https://artifacts.apis.io/1kosmos/authentication/1kosmos-authentication.yml
  title: ''
  type: Authentication
  url: authentication/1kosmos-authentication.yml
- group: auth
  href: https://artifacts.apis.io/1kosmos/scopes/1kosmos-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/1kosmos-scopes.yml
- group: design
  href: https://artifacts.apis.io/1kosmos/conventions/1kosmos-conventions.yml
  title: ''
  type: Conventions
  url: conventions/1kosmos-conventions.yml
- group: design
  href: https://artifacts.apis.io/1kosmos/errors/1kosmos-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/1kosmos-problem-types.yml
- group: design
  href: https://artifacts.apis.io/1kosmos/lifecycle/1kosmos-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/1kosmos-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/1kosmos/changelog/1kosmos-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/1kosmos-changelog.yml
- group: design
  href: https://artifacts.apis.io/1kosmos/conformance/1kosmos-conformance.yml
  title: ''
  type: Conformance
  url: conformance/1kosmos-conformance.yml
- group: design
  href: https://artifacts.apis.io/1kosmos/data-model/1kosmos-data-model.yml
  title: ''
  type: DataModel
  url: data-model/1kosmos-data-model.yml
- group: other
  href: https://artifacts.apis.io/1kosmos/asyncapi/1kosmos-idverify-events.yml
  title: ''
  type: EventCatalog
  url: asyncapi/1kosmos-idverify-events.yml
- group: agent
  href: https://artifacts.apis.io/1kosmos/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/1kosmos/llms/1kosmos-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/1kosmos-llms.txt
- group: other
  href: https://artifacts.apis.io/1kosmos/overlays/1kosmos-blockid-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/1kosmos-blockid-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/1kosmos/security/1kosmos-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/1kosmos-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/1kosmos/agentic-access/1kosmos-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/1kosmos-agentic-access.yml
- group: other
  href: https://artifacts.apis.io/1kosmos/privacy/1kosmos-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/1kosmos-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/1kosmos/compliance/1kosmos-compliance.yml
  title: ''
  type: Attestations
  url: compliance/1kosmos-compliance.yml
created: '2026-08-05'
description: 1Kosmos is a digital identity company whose BlockID platform combines identity proofing, document and biometric verification, and passwordless / FIDO2 authentication into a single tenant-scoped platform used across workforce, customer and citizen identity. The platform is delivered as a REST API surface (identity verification sessions, identity assurance level lookup, one-time passcodes, user management, access codes, W3C Verifiable Credentials and Verifiable Presentations, IAL2 identity-proofing workflows and reporting/metrics) plus first-party helper SDKs for NodeJS, Java, PHP, .NET, .NET Core and Go, and native Android/iOS mobile SDKs. 1Kosmos is Kantara-approved as a full-service credential service provider conformant with NIST SP 800-63-3 at IAL2/AAL2, is FIDO2 certified, holds SOC 2 Type II and ISO 27001, and holds a FedRAMP High authorization.
image: https://framerusercontent.com/images/CaZExN3h34OiuPCO41bzrgwhVc.png
layout: provider
modified: '2026-09-16'
name: 1Kosmos
nav: Providers
network: true
overview: '1Kosmos publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 71 APIs, including OTP API, ACR APIs API, Acr Controller API, and 68 more. Tagged areas include Identity, Authentication, Identity Verification, Passwordless, and Biometrics.


  The 1Kosmos catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  1Kosmos'' developer surface includes documentation, API reference, getting-started guide, signup flow, support, engineering blog, sandbox, and 28 more developer resources.'
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: 1Kosmos API Rules
  rule_count: 61
  severity_counts:
    error: 47
    hint: 0
    info: 2
    warn: 12
  slug: 1kosmos-rules
scopes:
- name: 1Kosmos Scopes
  scope_count: 3
  slug: 1kosmos-scopes
  summary_line: 3 scopes · authorizationCode/refreshToken
score:
  band: developing
  composite: 54.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.98
      facet: regulatory
      mean: 17.9
      score: 31.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.98
  coverage:
    artifact_dirs: 36
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 31.8
    contract_quality: 58.3
    developer_ergonomics: 76.2
    discoverability: 73.2
    operational_transparency: 38.1
  previous_composite: 54.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 71
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 31.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/1kosmos/1kosmos-2026-08-07T160649.png
security:
- kind: authentication
  name: 1Kosmos Authentication
  slug: 1kosmos-authentication
  summary_line: apiKey · 3 schemes
- kind: domain-security
  name: 1Kosmos Domain Security
  slug: 1kosmos-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 6
skills:
- name: Bootstrap a 1Kosmos BlockID tenant session
  slug: 1kosmos-bootstrap-tenant
  url: https://artifacts.apis.io/1kosmos/skills/1kosmos-bootstrap-tenant.md
- name: Run an IAL2 identity-proofing workflow
  slug: 1kosmos-ial2-proofing-workflow
  url: https://artifacts.apis.io/1kosmos/skills/1kosmos-ial2-proofing-workflow.md
- name: Send and verify a one-time passcode
  slug: 1kosmos-one-time-passcode
  url: https://artifacts.apis.io/1kosmos/skills/1kosmos-one-time-passcode.md
- name: Pull BlockID reports, metrics and audit logs
  slug: 1kosmos-reporting-and-audit
  url: https://artifacts.apis.io/1kosmos/skills/1kosmos-reporting-and-audit.md
- name: Issue and verify W3C Verifiable Credentials
  slug: 1kosmos-verifiable-credentials
  url: https://artifacts.apis.io/1kosmos/skills/1kosmos-verifiable-credentials.md
- name: Verify a government ID document with IDVerify
  slug: 1kosmos-verify-government-id
  url: https://artifacts.apis.io/1kosmos/skills/1kosmos-verify-government-id.md
slug: 1kosmos
tags:
- Identity
- Authentication
- Identity Verification
- Passwordless
- Biometrics
- Verifiable Credentials
- FIDO2
- Security
- Company
website: https://www.1kosmos.com/
---
