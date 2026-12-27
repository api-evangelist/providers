---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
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
    dynamic_client_registration: documented
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 118
  human_in_the_loop: 12
  name: Didomi Agentic Access
  operation_count: 190
  slug: didomi-agentic-access
  summary_line: 190 operations · 118 acting · 12 human-in-the-loop
api_count: 1
apis:
- description: The Didomi Web SDK is the browser-side library that renders consent notices, preference centers, and privacy widgets, gates third-party tags on user consent, and writes IAB TCF v2 / GPP / Didomi conse
  name: Didomi Web SDK
  slug: didomi-web-sdk
- description: Didomi's Android and Android TV SDK delivers native consent notices, preference popups, and TCF / GPP / Didomi consent string generation in Java / Kotlin / Jetpack Compose apps. It shares consent with
  name: Didomi Android SDK
  slug: didomi-android-sdk
- description: The iOS / tvOS / Mac Catalyst SDK renders Didomi consent notices and preference centers natively in Swift and Objective-C apps, coordinates Apple's App Tracking Transparency (ATT) prompt with consent,
  name: Didomi iOS SDK
  slug: didomi-ios-sdk
- description: Didomi maintains first-party CMP plugins for React Native, Flutter, Unity (games and game consoles), Vega OS (LG webOS smart TVs), and Google AMP. Each wraps the platform's notice rendering, consent s
  name: Didomi Cross-Platform SDKs (React Native, Flutter, Unity, Vega OS, AMP)
  slug: didomi-cross-platform-sdks
- description: Open-source libraries published under github.com/didomi for encoding, decoding, and validating the Didomi consent string and the IAB TCF v2 consent string. Includes TypeScript (`consent-string`, `cons
  name: Didomi Consent String Toolkit
  slug: didomi-consent-string-toolkit
- baseURL: https://api.didomi.io/v1
  baseurl_source: declared
  description: The consents/events API from Didomi — 2 operation(s) for consents/events.
  name: Didomi consents/events API
  phrasing_intents:
  - id: getConsentsEvents
    intent: List consent events for a user
    question: What consent events has a user given in my organization?
  - id: postConsentsEvents
    intent: Log a user consent event
    question: How do I update a user's consent status by logging an event?
  - id: deleteConsentsEvents
    intent: Delete many consent events
    question: How do I remove several consent events for a user at once?
  - id: getConsentsEventsById
    intent: Get one consent event
    question: What exactly happened in a single consent event?
  - id: patchConsentsEventsById
    intent: Update a consent event
    question: Can I correct a mistake in a consent event?
  - id: deleteConsentsEventsById
    intent: Delete one consent event
    question: How do I remove a single consent event?
  phrasing_ops: 6
  slug: didomi-consents-events-api
- baseURL: https://api.didomi.io/v1
  baseurl_source: declared
  description: The consents/proofs API from Didomi — 2 operation(s) for consents/proofs.
  name: Didomi consents/proofs API
  phrasing_intents:
  - id: postConsentsProofs
    intent: Upload a proof of consent
    question: How do I upload a file as proof of a user's consent?
  - id: getConsentsProofsById
    intent: Get a consent proof
    question: Can I download a proof of consent I uploaded?
  phrasing_ops: 2
  slug: didomi-consents-proofs-api
- baseURL: https://api.didomi.io/v1
  baseurl_source: declared
  description: The consents/tokens API from Didomi — 1 operation(s) for consents/tokens.
  name: Didomi Consents/tokens API
  phrasing_intents:
  - id: postConsentsTokens
    intent: Create a consent token for a user
    question: How do I create a consent token for a user?
  phrasing_ops: 1
  slug: didomi-consents-tokens-api
- baseURL: https://api.didomi.io/v1
  baseurl_source: declared
  description: The consents/users API from Didomi — 2 operation(s) for consents/users.
  name: Didomi Consents/users API
  phrasing_intents:
  - id: getConsentsUsers
    intent: List users and their consent status
    question: Which users have given consent across my organization?
  - id: postConsentsUsers
    intent: Create a user with consent status
    question: How do I register a new user and store their consent status?
  - id: getConsentsUsersById
    intent: Get a user and their consent status
    question: What consent status does a specific user have?
  - id: patchConsentsUsersById
    intent: Update a user's consent status
    question: How do I change a user's consent status?
  - id: deleteConsentsUsersById
    intent: Delete a user
    question: How do I delete a user from my organization?
  phrasing_ops: 5
  slug: didomi-consents-users-api
- baseURL: https://api.didomi.io/v1
  baseurl_source: declared
  description: Manage cookies set by a property
  name: Didomi Cookies API
  phrasing_intents:
  - id: getCookies
    intent: List cookies set by a property
    question: Which cookies does a property set?
  - id: postCookies
    intent: Create a cookie for a property
    question: How do I add a new cookie to a property?
  - id: getCookiesById
    intent: Get a cookie set by a property
    question: What domain and lifetime does a specific cookie have?
  - id: putCookiesById
    intent: Replace a cookie's properties
    question: How do I overwrite every field of an existing cookie?
  - id: patchCookiesById
    intent: Partially update a cookie
    question: Can I change just a cookie's domain or lifetime?
  - id: deleteCookiesById
    intent: Delete a cookie
    question: How do I remove a cookie from a property?
  phrasing_ops: 6
  slug: didomi-cookies-api
- baseURL: https://api.didomi.io/v1
  baseurl_source: declared
  description: The dashboards-urls API from Didomi — 1 operation(s) for dashboards-urls.
  name: Didomi Dashboards URLs API
  phrasing_intents:
  - id: getAnalyticsDashboardsUrls
    intent: Get signed URLs for analytics dashboards
    question: How do I get a signed URL to open an analytics dashboard?
  phrasing_ops: 1
  slug: didomi-dashboards-urls-api
- baseURL: https://api.didomi.io/v1
  baseurl_source: declared
  description: Provisioned domains for consent notices and privacy centers
  name: Didomi Domains API
  phrasing_intents:
  - id: getDomains
    intent: List domains
    question: Which domains have I registered in Didomi?
  - id: postDomains
    intent: Create a domain
    question: How do I register a new domain with Didomi for CMP notices?
  - id: getDomainsById
    intent: Get a domain
    question: What are the settings of one domain?
  - id: putDomainsById
    intent: Update a domain
    question: How do I change the status of an existing domain?
  - id: patchDomainsById
    intent: Partially update a domain
    question: How do I disable a domain without replacing it?
  - id: deleteDomainsById
    intent: Delete a managed domain
    question: Can I delete a managed domain?
  phrasing_ops: 6
  slug: didomi-domains-api
- baseURL: https://api.didomi.io/v1
  baseurl_source: declared
  description: The Integrations API from Didomi — 1 operation(s) for integrations.
  name: Didomi Integrations API
  phrasing_intents:
  - id: postPlatformIntegrationsSessions
    intent: Mint a JWT for a custodial integration
    question: How does a custodial integration authenticate to the Admin API?
  phrasing_ops: 1
  slug: didomi-integrations-api
- baseURL: https://api.didomi.io/v1
  baseurl_source: declared
  description: Manage API keys
  name: Didomi Keys API
  phrasing_intents:
  - id: getKeys
    intent: List API keys
    question: Which API keys have I been issued?
  - id: postKeys
    intent: Create a new API key
    question: How do I create a new API key to authenticate requests to the Didomi API?
  - id: getKeysById
    intent: Retrieve an API key
    question: What are the details of one API key?
  - id: putKeysById
    intent: Replace an existing API key's data
    question: How do I replace the full definition of an API key I already created?
  - id: patchKeysById
    intent: Partially update an API key
    question: How do I disable an API key without deleting it?
  - id: deleteKeysById
    intent: Delete an API key
    question: How do I revoke an API key I no longer need?
  phrasing_ops: 6
  slug: didomi-keys-api
- baseURL: https://api.didomi.io/v1
  baseurl_source: declared
  description: List of available languages for the SDKs
  name: Didomi Languages API
  phrasing_intents:
  - id: getLanguages
    intent: List supported languages and locales
    question: Which languages and locales does the platform support?
  phrasing_ops: 1
  slug: didomi-languages-api
- baseURL: https://api.didomi.io/v1
  baseurl_source: declared
  description: Manage members of an organization
  name: Didomi Members API
  phrasing_intents:
  - id: getMembers
    intent: List members of an organization
    question: Who are the members of my organization?
  - id: postMembers
    intent: Add a user to an organization
    question: How do I add a new user to my organization?
  - id: getMembersById
    intent: Get one organization member
    question: What role does a specific member hold?
  - id: patchMembersById
    intent: Update an organization member
    question: Can I change a member's role after adding them?
  - id: deleteMembersById
    intent: Remove a member from an organization
    question: How do I remove a user from my organization?
  phrasing_ops: 5
  slug: didomi-members-api
- baseURL: https://api.didomi.io/v1
  baseurl_source: declared
  description: A metadata service
  name: Didomi Metadata API
  phrasing_intents:
  - id: postMetadataPartnersDeprecate
    intent: Deprecate a partner in the metadata
    question: How do I mark a partner as deprecated in the metadata?
  - id: getMetadataVendors
    intent: Find vendors by URL
    question: Which vendors are used on a given URL?
  - id: postMetadataVendors
    intent: Create a vendor for a property
    question: How do I add a vendor to a privacy center property?
  - id: getMetadataVendorsById
    intent: Get a vendor
    question: What metadata is stored for one vendor?
  - id: putMetadataVendorsById
    intent: Replace a vendor
    question: How do I overwrite a vendor's metadata?
  - id: patchMetadataVendorsById
    intent: Partially update a vendor
    question: Can I change just a vendor's status?
  - id: deleteMetadataVendorsById
    intent: Delete a vendor
    question: How do I remove a vendor from a privacy center?
  - id: getMetadataPartnersCategories
    intent: List partners categories
    question: What categories are vendors grouped into?
  phrasing_ops: 31
  slug: didomi-metadata-api
- baseURL: https://api.didomi.io/v1
  baseurl_source: declared
  description: The metadata-purpose-regulation-override API from Didomi — 2 operation(s) for metadata-purpose-regulation-override.
  name: Didomi Metadata Purpose Regulation Override API
  phrasing_intents:
  - id: getMetadataPurposesRegulationsOverrides
    intent: List metadata purpose regulation overrides
    question: Which metadata purposes are overridden for each regulation?
  - id: postMetadataPurposesRegulationsOverrides
    intent: Override a metadata purpose for regulations
    question: How do I make a metadata purpose apply to a regulation?
  - id: getMetadataPurposesRegulationsOverridesById
    intent: Get a metadata purpose regulation override
    question: What regulations does a given override cover?
  - id: putMetadataPurposesRegulationsOverridesById
    intent: Replace a metadata purpose regulation override
    question: How do I replace all fields of a metadata purpose override?
  - id: patchMetadataPurposesRegulationsOverridesById
    intent: Partially update a metadata purpose override
    question: Can I change just the regulations on an override?
  - id: deleteMetadataPurposesRegulationsOverridesById
    intent: Delete a metadata purpose regulation override
    question: How do I remove a metadata purpose override?
  phrasing_ops: 6
  slug: didomi-metadata-purpose-regulation-override-api
- baseURL: https://api.didomi.io/v1
  baseurl_source: declared
  description: The notices API from Didomi — 18 operation(s) for notices.
  name: Didomi Notices API
  phrasing_intents:
  - id: getWidgetsNoticesTexts
    intent: List notice text templates
    question: Which notice text templates are available for my organization?
  - id: postWidgetsNoticesTexts
    intent: Create a notice text template
    question: How do I create a new notice text template for a privacy experience?
  - id: getWidgetsNoticesTextsById
    intent: Get a notice text template
    question: What notice text template is stored under a given ID?
  - id: putWidgetsNoticesTextsById
    intent: Update a notice text
    question: How do I rename an existing notice text?
  - id: patchWidgetsNoticesTextsById
    intent: Partially update a notice text template
    question: Can I change just the name of an existing notice text template?
  - id: getWidgetsNoticesTextsContents
    intent: List notice text versions
    question: Which versions of a notice text exist?
  - id: postWidgetsNoticesTextsContents
    intent: Create a notice text content version
    question: How do I submit a new version of a notice text for approval?
  - id: getWidgetsNoticesTextsContentsById
    intent: Get a notice text content version
    question: What does a specific notice text content version contain?
  phrasing_ops: 38
  slug: didomi-notices-api
- baseURL: https://api.didomi.io/v1
  baseurl_source: declared
  description: Manage organizations
  name: Didomi Organizations API
  phrasing_intents:
  - id: getOrganizations
    intent: List organizations I belong to
    question: Which organizations does my user account have access to?
  - id: postOrganizations
    intent: Create an organization
    question: How do I create a new organization for a client?
  - id: getOrganizationsById
    intent: Get an organization
    question: What details are stored for one organization?
  - id: putOrganizationsById
    intent: Replace an organization's details
    question: How do I overwrite every field of an organization at once?
  - id: patchOrganizationsById
    intent: Partially update an organization
    question: Can I change just the website of an organization?
  - id: deleteOrganizationsById
    intent: Delete an organization
    question: How do I delete an organization I no longer need?
  phrasing_ops: 6
  slug: didomi-organizations-api
- baseURL: https://api.didomi.io/v1
  baseurl_source: declared
  description: Manage organization source systems
  name: Didomi Organizations Source Systems API
  phrasing_intents:
  - id: getOrganizationsSourceSystems
    intent: List organization source system mappings
    question: Which source systems are mapped to my organization?
  - id: postOrganizationsSourceSystems
    intent: Map an organization to a source system
    question: How do I connect my organization to a source system?
  phrasing_ops: 2
  slug: didomi-organizations-source-systems-api
- baseURL: https://api.didomi.io/v1
  baseurl_source: declared
  description: The partners API from Didomi — 2 operation(s) for partners.
  name: Didomi Partners API
  phrasing_intents:
  - id: getMetadataPartners
    intent: List partners
    question: Which vendors are in the partner list?
  - id: postMetadataPartners
    intent: Create a partner
    question: How do I add a new vendor to the partner list?
  - id: getMetadataPartnersById
    intent: Get a partner
    question: What details are stored for one partner?
  - id: putMetadataPartnersById
    intent: Replace a partner
    question: How do I overwrite a partner's details completely?
  - id: patchMetadataPartnersById
    intent: Update a partner
    question: How do I change just a partner's website or contact?
  - id: deleteMetadataPartnersById
    intent: Delete a partner
    question: How do I remove a vendor from the partner list?
  phrasing_ops: 6
  slug: didomi-partners-api
- baseURL: https://api.didomi.io/v1
  baseurl_source: declared
  description: The partners-default-purposes API from Didomi — 1 operation(s) for partners-default-purposes.
  name: Didomi Partners Default Purposes API
  phrasing_intents:
  - id: getMetadataPartnersDefaultPurposes
    intent: List partner-default purpose associations
    question: Which purposes are set as default for each partner?
  - id: postMetadataPartnersDefaultPurposes
    intent: Set a default purpose for a partner
    question: How do I make a partner's purpose the default for its organization?
  phrasing_ops: 2
  slug: didomi-partners-default-purposes-api
- baseURL: https://api.didomi.io/v1
  baseurl_source: declared
  description: The partners-legitimate-interest-purposes API from Didomi — 1 operation(s) for partners-legitimate-interest-purposes.
  name: Didomi Partners Legitimate Interest Purposes API
  phrasing_intents:
  - id: getMetadataPartnersLegitimateInterestPurposes
    intent: List partner legitimate interest purposes
    question: Which partners are allowed to use legitimate interest for a given purpose?
  - id: postMetadataPartnersLegitimateInterestPurposes
    intent: Allow a partner to use a purpose under legitimate interest
    question: How do I let a partner rely on legitimate interest for a purpose?
  phrasing_ops: 2
  slug: didomi-partners-legitimate-interest-purposes-api
- baseURL: https://api.didomi.io/v1
  baseurl_source: declared
  description: The partners-spi-purposes API from Didomi — 1 operation(s) for partners-spi-purposes.
  name: Didomi Partners Spi Purposes API
  phrasing_intents:
  - id: getMetadataPartnersSpiPurposes
    intent: List partner-purpose associations
    question: Which partners are allowed to use a given purpose?
  - id: postMetadataPartnersSpiPurposes
    intent: Associate a partner with a partner purpose
    question: Can I link a partner to a partner purpose?
  phrasing_ops: 2
  slug: didomi-partners-spi-purposes-api
- baseURL: https://api.didomi.io/v1
  baseurl_source: declared
  description: The partners-storages API from Didomi — 2 operation(s) for partners-storages.
  name: Didomi Partners Storages API
  phrasing_intents:
  - id: getMetadataPartnersStorages
    intent: List partner storages
    question: Which cookies and web storage items does my partner use?
  - id: postMetadataPartnersStorages
    intent: Create a partner storage
    question: How do I register a cookie a partner uses for a purpose?
  - id: getMetadataPartnersStoragesById
    intent: Get a partner storage
    question: What type and domain does one partner storage have?
  - id: putMetadataPartnersStoragesById
    intent: Replace a partner storage
    question: How do I overwrite a partner storage's properties?
  - id: patchMetadataPartnersStoragesById
    intent: Partially update a partner storage
    question: Can I change just the domain of a partner storage?
  - id: deleteMetadataPartnersStoragesById
    intent: Delete a partner storage
    question: Can I remove a partner storage I no longer use?
  phrasing_ops: 6
  slug: didomi-partners-storages-api
- baseURL: https://api.didomi.io/v1
  baseurl_source: declared
  description: Manage premium features
  name: Didomi Premium Features API
  phrasing_intents:
  - id: getPremiumFeatures
    intent: List premium features
    question: Which premium features are enabled for my organization?
  - id: getPremiumFeaturesById
    intent: Get a premium feature
    question: What features are included in a specific premium feature?
  - id: putPremiumFeaturesById
    intent: Replace a premium feature's features
    question: How do I fully replace the features of a premium feature?
  - id: patchPremiumFeaturesById
    intent: Partially update a premium feature
    question: Can I turn on just one feature in a premium feature without resending the rest?
  phrasing_ops: 4
  slug: didomi-premium-features-api
- baseURL: https://api.didomi.io/v1
  baseurl_source: declared
  description: Manage privacy centers
  name: Didomi Privacy Centers API
  phrasing_intents:
  - id: getPrivacyCenters
    intent: List privacy centers
    question: Which privacy centers do I have access to?
  - id: postPrivacyCenters
    intent: Create a privacy center
    question: How do I set up a privacy center for my website?
  - id: getPrivacyCentersById
    intent: Get a privacy center
    question: What are the settings of one privacy center?
  - id: putPrivacyCentersById
    intent: Replace a privacy center
    question: How do I overwrite every setting of a privacy center at once?
  - id: patchPrivacyCentersById
    intent: Partially update a privacy center
    question: How do I change just the privacy policy of a privacy center?
  - id: deletePrivacyCentersById
    intent: Delete a privacy center
    question: How do I delete a privacy center?
  phrasing_ops: 6
  slug: didomi-privacy-centers-api
- baseURL: https://api.didomi.io/v1
  baseurl_source: declared
  description: The purposes API from Didomi — 3 operation(s) for purposes.
  name: Didomi Purposes API
  phrasing_intents:
  - id: getMetadataPurposesRestrictions
    intent: List purposes available for restrictions
    question: Which purposes can I restrict consent for?
  - id: getMetadataPurposes
    intent: List consent purposes
    question: What purposes are defined for consent?
  - id: postMetadataPurposes
    intent: Create a consent purpose
    question: How do I add a new purpose for user consent?
  - id: getMetadataPurposesById
    intent: Get one consent purpose
    question: What details are stored for a single purpose?
  - id: putMetadataPurposesById
    intent: Replace a consent purpose
    question: How do I overwrite all fields of an existing purpose?
  - id: patchMetadataPurposesById
    intent: Partially update a consent purpose
    question: Can I change just the description of an existing purpose?
  - id: deleteMetadataPurposesById
    intent: Delete a consent purpose
    question: How do I remove a purpose I no longer need?
  phrasing_ops: 7
  slug: didomi-purposes-api
- baseURL: https://api.didomi.io/v1
  baseurl_source: declared
  description: The purposes-groups API from Didomi — 2 operation(s) for purposes-groups.
  name: Didomi Purposes Groups API
  phrasing_intents:
  - id: getMetadataPurposesGroups
    intent: List purposes groups
    question: What purposes groups are defined in our consent platform?
  - id: postMetadataPurposesGroups
    intent: Create a purposes group
    question: How do I group several purposes together?
  - id: getMetadataPurposesGroupsById
    intent: Get a purposes group
    question: What purposes belong to a given purposes group?
  - id: putMetadataPurposesGroupsById
    intent: Replace a purposes group
    question: How do I overwrite a purposes group's name and description?
  - id: patchMetadataPurposesGroupsById
    intent: Partially update a purposes group
    question: Can I rename a purposes group without resending all its properties?
  - id: deleteMetadataPurposesGroupsById
    intent: Delete a purposes group
    question: Can I delete a purposes group we no longer use?
  phrasing_ops: 6
  slug: didomi-purposes-groups-api
- baseURL: https://api.didomi.io/v1
  baseurl_source: declared
  description: Manage quotas
  name: Didomi Quotas API
  phrasing_intents:
  - id: getQuotas
    intent: List data usage quotas
    question: Which data usage quotas does my organization have?
  - id: getQuotasById
    intent: Get one data usage quota
    question: What are the limits of a specific quota?
  phrasing_ops: 2
  slug: didomi-quotas-api
- baseURL: https://api.didomi.io/v1
  baseurl_source: declared
  description: Manage secrets
  name: Didomi Secrets API
  phrasing_intents:
  - id: getSecrets
    intent: List secrets
    question: Which secrets do I have access to?
  - id: postSecrets
    intent: Create a secret
    question: How do I store a new secret?
  - id: getSecretsById
    intent: Get a secret
    question: How do I read one secret by ID?
  - id: putSecretsById
    intent: Replace a secret
    question: How do I overwrite a secret's value?
  - id: patchSecretsById
    intent: Partially update a secret
    question: Can I change just a secret's description?
  - id: deleteSecretsById
    intent: Delete a secret
    question: How do I delete a secret?
  phrasing_ops: 6
  slug: didomi-secrets-api
- baseURL: https://api.didomi.io/v1
  baseurl_source: declared
  description: Manage sessions
  name: Didomi Sessions API
  phrasing_intents:
  - id: getSessionsById
    intent: Get a session by id
    question: How do I look up a session by its id?
  - id: postSessions
    intent: Create a session to authenticate
    question: How do I authenticate against the Didomi API and get an access token?
  phrasing_ops: 2
  slug: didomi-sessions-api
- baseURL: https://api.didomi.io/v1
  baseurl_source: declared
  description: Manage SSO connections
  name: Didomi SSO Connections API
  phrasing_intents:
  - id: getSsoConnections
    intent: List SSO connections
    question: Which SSO connections are configured for my organization?
  - id: postSsoConnections
    intent: Create a SSO connection
    question: How do I set up single sign-on for an organization group?
  - id: patchSsoConnectionsById
    intent: Patch an SSO connection
    question: Can I change the sign-in URL of an existing SSO connection?
  phrasing_ops: 3
  slug: didomi-sso-connections-api
- baseURL: https://api.didomi.io/v1
  baseurl_source: declared
  description: Manage the taxonomy for vendors
  name: Didomi Taxonomies API
  phrasing_intents:
  - id: getTaxonomiesVendors
    intent: List vendor taxonomy items
    question: Which vendors are in the vendor taxonomy?
  - id: postTaxonomiesVendors
    intent: Add a vendor to the taxonomy
    question: How do I add a new vendor to the vendor taxonomy?
  - id: getTaxonomiesVendorsById
    intent: Get a vendor taxonomy item
    question: What does one vendor taxonomy item contain?
  - id: putTaxonomiesVendorsById
    intent: Replace a vendors taxonomic entry
    question: How do I overwrite the whole vendors taxonomy entry?
  - id: patchTaxonomiesVendorsById
    intent: Partially update a vendors taxonomic entry
    question: Can I change just the status of a vendors taxonomy entry?
  - id: deleteTaxonomiesVendorsById
    intent: Delete a vendor taxonomy item
    question: How do I remove a vendor from the vendor taxonomy?
  phrasing_ops: 6
  slug: didomi-taxonomies-api
- baseURL: https://api.didomi.io/v1
  baseurl_source: declared
  description: Manage vendors used by a property
  name: Didomi Vendors API
  phrasing_intents:
  - id: getVendors
    intent: List vendors used by a property
    question: Which vendors does a given property use?
  - id: postVendors
    intent: Create a vendor for a property
    question: How do I add a new vendor to one of my properties?
  - id: getVendorsById
    intent: Get a vendor used by a property
    question: What metadata and status does a property vendor have?
  - id: putVendorsById
    intent: Replace a property vendor
    question: Can I overwrite every field of a vendor on a property at once?
  - id: patchVendorsById
    intent: Partially update a property vendor
    question: Can I change just a vendor's status on one property?
  - id: deleteVendorsById
    intent: Delete a vendor
    question: How do I remove a vendor from a property?
  phrasing_ops: 6
  slug: didomi-vendors-api
- baseURL: https://api.didomi.io/v1
  baseurl_source: declared
  description: The widgets/notices/remote-configs API from Didomi — 1 operation(s) for widgets/notices/remote-configs.
  name: Didomi Widgets/notices/remote Configs API
  phrasing_intents:
  - id: postWidgetsNoticesRemoteConfigs
    intent: Deploy a notice SDK config to production
    question: How do I push a new notice configuration to production for my property?
  phrasing_ops: 1
  slug: didomi-widgets-notices-remote-configs-api
arazzos:
- description: Create a vendor taxonomy item, register a cookie classified with it, and read the cookie back.
  name: Didomi Classify a Vendor and Register a Cookie
  slug: didomi-classify-and-register-cookie-workflow
- description: Create an end user, patch it to assign your organization's internal user ID, and read it back.
  name: Didomi Create a Consent User and Assign an Internal ID
  slug: didomi-create-and-assign-consent-user-workflow
- description: Create a privacy center for an organization and read it back to confirm it was created.
  name: Didomi Create and Verify a Privacy Center
  slug: didomi-create-privacy-center-workflow
- description: Look up an end user by your internal ID and fulfil a right-to-erasure request by deleting their consent record.
  name: Didomi Data Subject Erasure Request
  slug: didomi-data-subject-erasure-workflow
- description: Create a consent notice, deploy a notice configuration to production, and confirm the deployment.
  name: Didomi Deploy a Consent Notice
  slug: didomi-deploy-notice-workflow
- description: Create a consent notice, group it under a new notice template, and read the template back.
  name: Didomi Group Notices Under a Template
  slug: didomi-group-notices-template-workflow
- description: Create an end user, assign an internal ID, and issue a scoped JWT consent token for that user.
  name: Didomi Issue a Consent Token for an End User
  slug: didomi-issue-consent-token-workflow
- description: Create an organization, invite a first member into it, and read the organization back.
  name: Didomi Provision an Organization and Invite a Member
  slug: didomi-provision-organization-workflow
- description: Create a consent event for an end user, then branch on whether it is confirmed or pending approval.
  name: Didomi Record a Consent Event and Confirm Status
  slug: didomi-record-consent-event-workflow
- description: Register a cookie set by a property and read it back to confirm registration.
  name: Didomi Register and Verify a Cookie
  slug: didomi-register-cookie-workflow
- description: Create a notice text, submit a content version for the Didomi approval process, and read the content status.
  name: Didomi Submit Notice Text Content for Approval
  slug: didomi-submit-notice-text-content-workflow
- description: Upload a file as proof of consent for an organization and read it back to verify storage.
  name: Didomi Upload and Verify a Consent Proof
  slug: didomi-upload-consent-proof-workflow
artifact_total: 152
asyncapis:
- description: 'Outbound webhook events emitted by the Didomi platform when an end-user''s consent or preference state changes. PROVENANCE: Didomi publishes NO AsyncAPI document. This file is an API Evangelist generat'
  name: Didomi Consent Webhooks
  slug: didomi-consent-webhooks-asyncapi
- description: Didomi publishes a real outbound webhook surface. When an end-user changes a consent or preference on any of an organization's websites, apps or preference centers, Didomi POSTs a JSON payload to a cu
  name: Didomi Webhooks
  slug: didomi-webhooks
collections:
- collection_type: postman
  name: Didomi API
  slug: postman-didomi-platform-api
- collection_type: open
  name: Didomi consents/events API
  slug: open-didomi-consents-events-api
- collection_type: open
  name: Didomi consents/events consents/proofs API
  slug: open-didomi-consents-proofs-api
- collection_type: open
  name: Didomi consents/events consents/tokens API
  slug: open-didomi-consents-tokens-api
- collection_type: open
  name: Didomi consents/events consents/users API
  slug: open-didomi-consents-users-api
- collection_type: open
  name: Didomi consents/events cookies API
  slug: open-didomi-cookies-api
- collection_type: open
  name: Didomi consents/events dashboards-urls API
  slug: open-didomi-dashboards-urls-api
- collection_type: open
  name: Didomi consents/events domains API
  slug: open-didomi-domains-api
- collection_type: open
  name: Didomi consents/events Integrations API
  slug: open-didomi-integrations-api
- collection_type: open
  name: Didomi consents/events keys API
  slug: open-didomi-keys-api
- collection_type: open
  name: Didomi consents/events languages API
  slug: open-didomi-languages-api
- collection_type: open
  name: Didomi consents/events members API
  slug: open-didomi-members-api
- collection_type: open
  name: Didomi consents/events metadata API
  slug: open-didomi-metadata-api
- collection_type: open
  name: Didomi consents/events metadata-purpose-regulation-override API
  slug: open-didomi-metadata-purpose-regulation-override-api
- collection_type: open
  name: Didomi consents/events notices API
  slug: open-didomi-notices-api
- collection_type: open
  name: Didomi consents/events organizations API
  slug: open-didomi-organizations-api
- collection_type: open
  name: Didomi consents/events organizations-source-systems API
  slug: open-didomi-organizations-source-systems-api
- collection_type: open
  name: Didomi consents/events partners API
  slug: open-didomi-partners-api
- collection_type: open
  name: Didomi consents/events partners-default-purposes API
  slug: open-didomi-partners-default-purposes-api
- collection_type: open
  name: Didomi consents/events partners-legitimate-interest-purposes API
  slug: open-didomi-partners-legitimate-interest-purposes-api
- collection_type: open
  name: Didomi consents/events partners-spi-purposes API
  slug: open-didomi-partners-spi-purposes-api
- collection_type: open
  name: Didomi consents/events partners-storages API
  slug: open-didomi-partners-storages-api
- collection_type: open
  name: Didomi API
  slug: open-didomi-platform-api
- collection_type: open
  name: Didomi consents/events premium-features API
  slug: open-didomi-premium-features-api
- collection_type: open
  name: Didomi consents/events privacy-centers API
  slug: open-didomi-privacy-centers-api
- collection_type: open
  name: Didomi consents/events purposes API
  slug: open-didomi-purposes-api
- collection_type: open
  name: Didomi consents/events purposes-groups API
  slug: open-didomi-purposes-groups-api
- collection_type: open
  name: Didomi consents/events quotas API
  slug: open-didomi-quotas-api
- collection_type: open
  name: Didomi consents/events secrets API
  slug: open-didomi-secrets-api
- collection_type: open
  name: Didomi consents/events sessions API
  slug: open-didomi-sessions-api
- collection_type: open
  name: Didomi consents/events sso-connections API
  slug: open-didomi-sso-connections-api
- collection_type: open
  name: Didomi consents/events taxonomies API
  slug: open-didomi-taxonomies-api
- collection_type: open
  name: Didomi consents/events vendors API
  slug: open-didomi-vendors-api
- collection_type: open
  name: Didomi consents/events widgets/notices/remote-configs API
  slug: open-didomi-widgets-notices-remote-configs-api
common:
- group: company
  title: ''
  type: Website
  url: https://www.didomi.io/
- group: other
  href: https://artifacts.apis.io/didomi/capabilities/didomi-capability-edges.yml
  title: Didomi Business Capability Map
  type: CapabilityMap
  url: capabilities/didomi-capability-edges.yml
- group: build
  href: https://artifacts.apis.io/didomi/packages/didomi-packages.yml
  title: Didomi Client Libraries and Distributions
  type: Packages
  url: packages/didomi-packages.yml
- group: build
  href: https://artifacts.apis.io/didomi/packages/didomi-packages.yml
  title: Didomi first-party SDK inventory with versions and publish dates
  type: SDKs
  url: packages/didomi-packages.yml
- group: agent
  href: https://artifacts.apis.io/didomi/llms/didomi-llms.txt
  title: Didomi llms.txt, saved verbatim from developers.didomi.io
  type: LLMsTxt
  url: llms/didomi-llms.txt
- group: agent
  href: https://artifacts.apis.io/didomi/mcp/didomi-mcp.yml
  title: Candidate MCP tool surface derived from the Didomi OpenAPI (Didomi ships no MCP server)
  type: X-MCPServerCandidate
  url: mcp/didomi-mcp.yml
- group: other
  href: https://artifacts.apis.io/didomi/overlays/didomi-platform-api-overlay.yaml
  title: OpenAPI Overlay 1.0.0 of API Evangelist enhancements to the Didomi Platform API
  type: Overlay
  url: overlays/didomi-platform-api-overlay.yaml
- group: design
  href: https://artifacts.apis.io/didomi/conformance/didomi-conformance.yml
  title: Didomi standards conformance, evidenced
  type: Conformance
  url: conformance/didomi-conformance.yml
- group: auth
  href: https://artifacts.apis.io/didomi/conformance/didomi-conformance.yml
  title: Published compliance and certification posture (ISO/IEC 27001:2022, GDPR, IAB TCF, IAB GPP, GPC, Google Consent Mode v2)
  type: Compliance
  url: conformance/didomi-conformance.yml
- group: design
  href: https://artifacts.apis.io/didomi/errors/didomi-problem-types.yml
  title: Didomi Platform API error catalog
  type: ErrorCatalog
  url: errors/didomi-problem-types.yml
- group: design
  href: https://artifacts.apis.io/didomi/lifecycle/didomi-lifecycle.yml
  title: Didomi API and SDK lifecycle
  type: Lifecycle
  url: lifecycle/didomi-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/didomi/lifecycle/didomi-lifecycle.yml
  title: Didomi backwards-compatibility and deprecation policy
  type: Deprecation
  url: lifecycle/didomi-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/didomi/changelog/didomi-changelog.yml
  title: Didomi per-SDK dated change log
  type: ChangeLog
  url: changelog/didomi-changelog.yml
- group: design
  href: https://artifacts.apis.io/didomi/conventions/didomi-conventions.yml
  title: Didomi Platform API cross-cutting runtime conventions
  type: Conventions
  url: conventions/didomi-conventions.yml
- group: design
  href: https://artifacts.apis.io/didomi/data-model/didomi-data-model.yml
  title: Didomi Platform API entity-relationship model
  type: DataModel
  url: data-model/didomi-data-model.yml
- group: design
  href: https://artifacts.apis.io/didomi/components/didomi-components.yml
  title: Didomi client-side and embeddable components
  type: Components
  url: components/didomi-components.yml
- group: docs
  href: https://artifacts.apis.io/didomi/asyncapi/didomi-consent-webhooks-asyncapi.yml
  title: AsyncAPI 3.0.0 for Didomi consent webhooks (generated from Didomi's published event catalog)
  type: AsyncAPI
  url: asyncapi/didomi-consent-webhooks-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/didomi/asyncapi/didomi-webhooks.yml
  title: Didomi outbound webhook catalog
  type: Webhooks
  url: asyncapi/didomi-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/didomi/skills/_index.yml
  title: Didomi Agent Skills index
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/didomi/security/didomi-vulnerability-disclosure.yml
  title: Didomi security contact and vulnerability disclosure route
  type: Security
  url: security/didomi-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/didomi/security/didomi-vulnerability-disclosure.yml
  title: Didomi vulnerability disclosure
  type: VulnerabilityDisclosure
  url: security/didomi-vulnerability-disclosure.yml
- group: start
  title: Didomi Developers Portal
  type: DeveloperPortal
  url: https://developers.didomi.io/
- group: docs
  title: Didomi Platform API reference (interactive, served from the API host)
  type: APIReference
  url: https://api.didomi.io/docs/
- group: build
  title: Didomi Postman workspace
  type: Postman
  url: https://www.postman.com/kinlaneapi/didomi/overview
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/didomi/consent-string/issues
- group: commercial
  title: BSD-3-Clause
  type: License
  url: https://github.com/didomi/consent-string/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/didomi/agentic-access/didomi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/didomi-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/didomi/security/didomi-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/didomi-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/didomi/security/didomi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/didomi-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/didomi/authentication/didomi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/didomi-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/didomi/overview
- group: design
  href: https://artifacts.apis.io/didomi/arazzo/didomi-classify-and-register-cookie-workflow.yml
  title: Didomi Classify a Vendor and Register a Cookie
  type: Arazzo
  url: arazzo/didomi-classify-and-register-cookie-workflow.yml
- group: design
  href: https://artifacts.apis.io/didomi/arazzo/didomi-create-and-assign-consent-user-workflow.yml
  title: Didomi Create a Consent User and Assign an Internal ID
  type: Arazzo
  url: arazzo/didomi-create-and-assign-consent-user-workflow.yml
- group: design
  href: https://artifacts.apis.io/didomi/arazzo/didomi-create-privacy-center-workflow.yml
  title: Didomi Create and Verify a Privacy Center
  type: Arazzo
  url: arazzo/didomi-create-privacy-center-workflow.yml
- group: design
  href: https://artifacts.apis.io/didomi/arazzo/didomi-data-subject-erasure-workflow.yml
  title: Didomi Data Subject Erasure Request
  type: Arazzo
  url: arazzo/didomi-data-subject-erasure-workflow.yml
- group: design
  href: https://artifacts.apis.io/didomi/arazzo/didomi-deploy-notice-workflow.yml
  title: Didomi Deploy a Consent Notice
  type: Arazzo
  url: arazzo/didomi-deploy-notice-workflow.yml
- group: design
  href: https://artifacts.apis.io/didomi/arazzo/didomi-group-notices-template-workflow.yml
  title: Didomi Group Notices Under a Template
  type: Arazzo
  url: arazzo/didomi-group-notices-template-workflow.yml
- group: design
  href: https://artifacts.apis.io/didomi/arazzo/didomi-issue-consent-token-workflow.yml
  title: Didomi Issue a Consent Token for an End User
  type: Arazzo
  url: arazzo/didomi-issue-consent-token-workflow.yml
- group: design
  href: https://artifacts.apis.io/didomi/arazzo/didomi-provision-organization-workflow.yml
  title: Didomi Provision an Organization and Invite a Member
  type: Arazzo
  url: arazzo/didomi-provision-organization-workflow.yml
- group: design
  href: https://artifacts.apis.io/didomi/arazzo/didomi-record-consent-event-workflow.yml
  title: Didomi Record a Consent Event and Confirm Status
  type: Arazzo
  url: arazzo/didomi-record-consent-event-workflow.yml
- group: design
  href: https://artifacts.apis.io/didomi/arazzo/didomi-register-cookie-workflow.yml
  title: Didomi Register and Verify a Cookie
  type: Arazzo
  url: arazzo/didomi-register-cookie-workflow.yml
- group: design
  href: https://artifacts.apis.io/didomi/arazzo/didomi-submit-notice-text-content-workflow.yml
  title: Didomi Submit Notice Text Content for Approval
  type: Arazzo
  url: arazzo/didomi-submit-notice-text-content-workflow.yml
- group: design
  href: https://artifacts.apis.io/didomi/arazzo/didomi-upload-consent-proof-workflow.yml
  title: Didomi Upload and Verify a Consent Proof
  type: Arazzo
  url: arazzo/didomi-upload-consent-proof-workflow.yml
- group: start
  title: ''
  type: Portal
  url: https://www.didomi.io
- group: docs
  title: ''
  type: Documentation
  url: https://developers.didomi.io/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.didomi.io/readme
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.didomi.io/cmp/web-sdk/getting-started
- group: start
  title: ''
  type: Console
  url: https://console.didomi.io
- group: start
  title: ''
  type: Signup
  url: https://www.didomi.io/contact-us
- group: commercial
  title: ''
  type: Pricing
  url: https://www.didomi.io/offers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.didomi.io/legal-notice
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.didomi.io/privacy-policy
- group: other
  title: ''
  type: CookiePolicy
  url: https://www.didomi.io/cookie-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.didomi.io
- group: company
  title: ''
  type: Blog
  url: https://www.didomi.io/blog
- group: operate
  title: ''
  type: Support
  url: https://support.didomi.io
- group: learn
  title: ''
  type: Training
  url: https://www.didomi.io/didomi-academy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/didomi
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/didomi
- group: build
  title: Didomi React component (npm)
  type: SDKs
  url: https://www.npmjs.com/package/@didomi/react
- group: build
  title: Didomi SDK for React Native
  type: SDKs
  url: https://github.com/didomi/react-native
- group: build
  title: Didomi Flutter plugin
  type: SDKs
  url: https://github.com/didomi/flutter
- group: build
  title: Didomi Unity plugin
  type: SDKs
  url: https://github.com/didomi/unity
- group: build
  title: Didomi iOS SDK (Swift Package)
  type: SDKs
  url: https://github.com/didomi/didomi-ios-sdk-spm
- group: build
  title: Didomi GTM template
  type: Tools
  url: https://github.com/didomi/gtm-template
- group: build
  title: Didomi Magento 2 extension
  type: Tools
  url: https://github.com/didomi/magento
- group: build
  title: mParticle JavaScript kit integration
  type: Tools
  url: https://github.com/didomi/mparticle-javascript-integration-didomi
- group: build
  title: Firebase Cloud Functions integration
  type: Tools
  url: https://github.com/didomi/firebase
- group: build
  title: Didomi implementation samples
  type: CodeExamples
  url: https://github.com/didomi/samples
- group: build
  title: Fastly reverse-proxy boilerplate
  type: CodeExamples
  url: https://github.com/didomi/boilerplate-fastly-reverse-proxy-didomi-cmp
- group: build
  title: AWS CloudFront reverse-proxy boilerplate
  type: CodeExamples
  url: https://github.com/didomi/boilerplate-aws-cloudfront-reverse-proxy-didomi-cmp
- group: build
  title: Cloudflare reverse-proxy boilerplate
  type: CodeExamples
  url: https://github.com/didomi/boilerplate-cloudflare-reverse-proxy-didomi-cmp
- group: design
  href: https://artifacts.apis.io/didomi/json-ld/didomi-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/didomi-context.jsonld
- group: design
  href: https://artifacts.apis.io/didomi/rules/didomi-rules.yml
  title: ''
  type: SpectralRules
  url: rules/didomi-rules.yml
- group: design
  href: https://artifacts.apis.io/didomi/vocabulary/didomi-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/didomi-vocabulary.yml
- group: commercial
  href: https://artifacts.apis.io/didomi/plans/didomi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/didomi-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/didomi/rate-limits/didomi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/didomi-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/didomi/finops/didomi-finops.yml
  title: ''
  type: FinOps
  url: finops/didomi-finops.yml
- group: other
  href: https://artifacts.apis.io/didomi/privacy/didomi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/didomi-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/didomi/compliance/didomi-compliance.yml
  title: ''
  type: Attestations
  url: compliance/didomi-compliance.yml
created: '2026-05-25'
description: Didomi is a Paris-based consent and preference management platform (CMP/PMP) that helps publishers, advertisers, retailers, and large enterprises collect, manage, and act on user privacy choices across web, mobile, CTV, and AMP surfaces. The platform covers GDPR, CCPA and the wider US state-law landscape, IAB TCF v2.x, Google Consent Mode v2, the IAB GPP, GPC, the EU DMA, Chilean Law 25, Australian privacy law, and other regulations through a single multi-regulation configuration model. Didomi exposes a JSON REST API (https://api.didomi.io/v1/) plus first-party SDKs for Web, iOS/tvOS, Android/Android TV, Unity, React Native, Flutter, Vega OS, and AMP, alongside IAB-compliant consent string tooling and reverse-proxy boilerplates for Fastly, CloudFront, and Cloudflare.
examples:
- key_count: 10
  name: Didomi Consent Event Example
  slug: didomi-consent-event-example
- key_count: 15
  name: Didomi Consent Notice Example
  slug: didomi-consent-notice-example
- key_count: 11
  name: Didomi Privacy Request Example
  slug: didomi-privacy-request-example
features:
- description: One Didomi notice can target GDPR, CCPA and the wider US-state landscape, TCF v2.x, GPP, GPC, EU DMA, Chilean Law 25, Australian privacy law, and Nordic regimes from a single multi-regulation configuration.
  name: Multi-regulation CMP
- description: Didomi is an IAB-registered CMP that emits, validates, and decodes TCF v2.x and IAB GPP consent strings and honors Global Privacy Control signals.
  name: IAB TCF v2.x / GPP / GPC compliance
- description: Native, certified Google Consent Mode v2 integration on Web and Mobile, plus Amazon Consent Signal and Microsoft UET Consent Mode bridges.
  name: Google Consent Mode v2
- description: A separately licensed Preference Management module exposing custom preference centers, headless preference widgets, marketing channel preferences, and email/SMS opt-in flows.
  name: Preference Management Platform (PMP)
- description: DSAR / privacy-request intake forms, internal workflow, evidence storage, and reporting for GDPR Articles 15-22 and CCPA opt-out / delete rights.
  name: Privacy Requests Management
- description: Automated scanning of websites and apps for vendor coverage, unauthorized tags, and CMP behavior; CSV / Excel compliance reports surfaced via the Platform API and Console.
  name: Compliance Monitoring & Reports
- description: Configurable, themed widgets (preference centers, DSAR forms, headless React widgets, embeddable widgets) deployable on Didomi-managed or customer-owned domains.
  name: Privacy Widgets
- description: Serve consent notices from the customer's own domain via DNS delegation or via reverse-proxy boilerplates for Fastly, AWS CloudFront, and Cloudflare.
  name: Consent Notice on Custom Domain
- description: Authenticated users can carry their consent state across domains and across devices via the platform's tokens and links APIs.
  name: Cross-device / cross-domain consent sharing
- description: Server-side tagging product (Addingwell, acquired by Didomi) integrated with the consent model for first-party tagging without browser-side third-party calls.
  name: Server-side Google Tag Manager (Addingwell)
- description: First-party SDKs for Web, iOS / tvOS / Mac Catalyst, Android / Android TV, React Native, Flutter, Unity, Vega OS (LG smart TVs), and Google AMP.
  name: Cross-Platform SDKs
- description: Open-source consent-string encoders / decoders in TypeScript, Rust (with C and Java FFI), and Go, plus the iabtcf-es TCF v2 toolkit fork.
  name: Open Consent String tooling
- description: Platform API uses short-lived (one-hour) JWT access tokens obtained by exchanging API key + secret against POST /v1/sessions.
  name: JWT bearer authentication
- description: 100 requests per 15 seconds per organization across most routes, with the high-volume /consents/* family exempt; RateLimit / RateLimit-Policy headers and 429 + Retry-After when exceeded.
  name: Token-bucket rate limiting
- description: Programmatic management of organization members, roles, SSO connections, partner-portal sessions, and per-key API quotas via the Platform API.
  name: SSO and member management
finops:
- has_sources: true
  method: derived
  name: Didomi Finops
  primary_unit: ''
  service_category: ''
  slug: didomi-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/didomi.png
integrations:
- description: First-class Didomi GTM template and native integration; certified Google Consent Mode v2 signal delivery.
  name: Google Tag Manager
- description: Pass TCF consent signal and non-personalized-ads (NPA) fallback to Google ad stack.
  name: Google Ad Manager / AdSense / AdX
- description: Documented integration patterns for managing tag firing under Didomi consent.
  name: Adobe Launch / Adobe DTM
- description: Native Tealium integration for tag governance under Didomi consent.
  name: Tealium iQ
- description: Tag firing control through Eulerian tag management.
  name: Eulerian
- description: Pass TCF v2 / US state-law consent to Prebid header bidding wrappers.
  name: Prebid
- description: Forward consent state to Salesforce DMP / Krux.
  name: Salesforce DMP (Krux)
- description: Integration with Piano Analytics (formerly AT Internet) for consent-aware analytics.
  name: Piano Analytics (AT Internet)
- description: Consent integration with Kameleoon experimentation / personalization platform.
  name: Kameleoon
- description: Privacy-friendly analytics integration.
  name: Simple Analytics
- description: Native bridge to Amazon's consent signal for Amazon Publisher Services.
  name: Amazon Consent Signal
- description: Native bridge to Microsoft UET / Bing Ads consent mode.
  name: Microsoft UET Consent Mode
- description: First-party JavaScript kit integration for mParticle customer data platform.
  name: mParticle
- description: Didomi Magento 2 extension for consent management on Magento storefronts.
  name: Magento 2
- description: Cloud Functions integration to ship Didomi consent into the Firebase / Google ecosystem.
  name: Firebase
- description: Public Postman workspace and collections for the Platform API.
  name: Postman
json_schemas:
- name: Didomi Consent Event
  property_count: 10
  slug: didomi-consent-event
- name: Didomi Consent Notice
  property_count: 15
  slug: didomi-consent-notice
- name: Didomi Privacy Request (DSAR)
  property_count: 11
  slug: didomi-privacy-request
json_structures:
- name: Didomi Consent Event Structure
  property_count: 10
  slug: didomi-consent-event-structure
jsonld:
- class_count: 22
  name: Didomi Context
  property_count: 10
  slug: didomi-context
layout: provider
modified: '2026-08-13'
name: Didomi
nav: Providers
network: true
overview: 'Didomi publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 37 APIs, including consents/events API, consents/proofs API, Consents/tokens API, and 34 more. Tagged areas include Advertising, AdTech, CCPA, CMP, and Consent.


  The Didomi catalog on APIs.io includes 2 event-driven AsyncAPI specifications, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Didomi''s developer surface includes changelog, API reference, authentication, developer portal, documentation, getting-started guide, developer console, and 73 more developer resources.'
plans:
- name: Didomi Plans Pricing
  plan_count: 6
  slug: didomi-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 1
  name: Didomi Rate Limits
  slug: didomi-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Didomi — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: didomi-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Didomi API Rules
  rule_count: 10
  severity_counts:
    error: 4
    hint: 0
    info: 1
    warn: 5
  slug: didomi-rules
score:
  band: exemplar
  composite: 69.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    - against: base
      contribution: -7.47
      facet: open_source
      score: 0.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 74.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.57
  coverage:
    artifact_dirs: 43
    catalog_earned: 81.0
    catalog_earned_first_party: 20.0
    catalog_gap: 34.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 45.5
    contract_quality: 85.1
    developer_ergonomics: 75.0
    discoverability: 64.3
    operational_transparency: 76.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  open_source:
    applies: true
    score: 0.0
  previous_composite: 69.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 32
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/didomi/didomi-2026-06-20T180026.png
security:
- kind: authentication
  name: Didomi Authentication
  slug: didomi-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Didomi Domain Security
  slug: didomi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Didomi Vulnerability Disclosure
  slug: didomi-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Didomi Trust Center
  slug: didomi-trust-center
  summary_line: ISO 27001, GDPR
skill_count: 4
skills:
- name: didomi-authenticate
  slug: didomi-authenticate
  url: https://artifacts.apis.io/didomi/skills/didomi-authenticate.md
- name: didomi-deploy-notice
  slug: didomi-deploy-notice
  url: https://artifacts.apis.io/didomi/skills/didomi-deploy-notice.md
- name: didomi-dsar-erasure
  slug: didomi-dsar-erasure
  url: https://artifacts.apis.io/didomi/skills/didomi-dsar-erasure.md
- name: didomi-record-consent
  slug: didomi-record-consent
  url: https://artifacts.apis.io/didomi/skills/didomi-record-consent.md
slug: didomi
solutions:
- description: IAB TCF v2.x CMP specialized for ad-funded publishers and media groups.
  name: CMP for Publishers
- description: Consent capture and forwarding for advertiser stacks, MarTech tools, and CDPs.
  name: CMP for Advertisers and Brands
- description: Native CTV consent for Vega OS, Android TV, tvOS, and other TV runtimes.
  name: CMP for Connected TV
- description: iOS / Android / cross-platform consent management coordinated with ATT and Google Consent Mode v2.
  name: CMP for Mobile Apps
- description: Marketing-preference and channel-opt-in management beyond regulatory consent.
  name: Preference Management Platform
- description: GDPR / CCPA DSAR intake, internal workflow, and audit-grade evidence.
  name: Privacy Requests
- description: Continuous scanning of digital properties for vendor coverage, unauthorized tags, and CMP misconfigurations.
  name: Compliance Monitoring
- description: Server-side Google Tag Manager product acquired by Didomi, integrated with the Didomi consent model.
  name: Addingwell - Server-side Tagging
tags:
- Advertising
- AdTech
- CCPA
- CMP
- Consent
- Consent Management
- DSAR
- Privacy
- GDPR
- IAB TCF
- MarTech
- Preference Management
- Privacy Requests
- Regulatory Compliance
use_cases:
- description: News publishers and media groups (Yahoo, large French / European publishers) use Didomi as their IAB TCF CMP so SSPs and DSPs receive valid consent signals and ad inventory is monetizable under GDPR.
  name: Publisher CMP for ad monetization
- description: Retail and e-commerce brands (Lacoste, Rakuten, Michelin) capture consent for analytics, personalization, marketing, and CRM channels via the CMP and Preference Management Platform.
  name: Retailer / e-commerce consent and preference
- description: CTV apps on LG webOS / Vega OS, Android TV, and tvOS use Didomi's native SDKs to render consent on TV screens and emit the same TCF / Didomi consent strings used on web.
  name: Connected TV CMP
- description: Enterprises route GDPR Article 15-22 and CCPA opt-out / delete requests through Didomi's Privacy Requests product, with audit-grade proofs and structured exports.
  name: DSAR / privacy-request intake at scale
- description: Media groups operating dozens of domains share a single consent across all properties and across user devices via consent tokens and links.
  name: Cross-domain / cross-device consent for media groups
- description: Marketing teams replace browser-side third-party tags with server-side Google Tag Manager via Addingwell, gated on Didomi consent.
  name: Server-side first-party tagging
website: https://www.didomi.io/
---
