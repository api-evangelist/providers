---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - scopes
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Gravatar Agentic Access
  operation_count: 12
  slug: gravatar-agentic-access
  summary_line: 12 operations · 5 acting
api_count: 1
apis:
- baseURL: https://0.gravatar.com
  baseurl_source: declared
  description: Operations about user avatars
  name: Gravatar Avatars API
  phrasing_intents:
  - id: getAvatars
    intent: List my avatars
    question: Which Gravatar images do I have uploaded?
  - id: uploadAvatar
    intent: Upload an avatar image
    question: How do I upload a new profile picture?
  - id: deleteAvatar
    intent: Delete an avatar
    question: Can I remove an old avatar?
  - id: updateAvatar
    intent: Update an avatar's rating or alt text
    question: Can I change the rating or alt text of an avatar?
  - id: setEmailAvatar
    intent: Set an avatar for an email
    question: How do I make a specific image my avatar for an email?
  phrasing_ops: 5
  slug: gravatar-avatars-api
- baseURL: https://0.gravatar.com
  baseurl_source: declared
  conformant_ops: 1
  description: Experimental operations that might be subject to change. Use with caution.
  name: Gravatar Experimental API
  phrasing_intents:
  - id: searchProfilesByVerifiedAccount
    intent: Find profiles with a verified account
    question: How do I find the Gravatar profile of someone who verified their GitHub account?
  - id: getVerifiedAccountServices
    intent: List services that can be verified
    question: Which third-party services can be used to verify a Gravatar profile?
  phrasing_ops: 2
  slug: gravatar-experimental-api
- baseURL: https://0.gravatar.com
  baseurl_source: declared
  description: Operations about user profiles
  name: Gravatar Profiles API
  phrasing_intents:
  - id: getProfileById
    intent: Look up a profile by identifier
    question: How do I get the profile for an email hash?
  - id: getProfile
    intent: Get my own profile
    question: What profile information is available for the user I'm authenticated as?
  - id: updateProfile
    intent: Update my own profile
    question: How do I change my display name or job title?
  - id: associatedEmail
    intent: Check an email against my account
    question: Is a given email hash linked to my account?
  phrasing_ops: 4
  slug: gravatar-profiles-api
- baseURL: https://0.gravatar.com
  baseurl_source: declared
  description: Operations about QR codes
  name: Gravatar Qr Code API
  phrasing_intents:
  - id: getQrCodeBySha256Hash
    intent: Get a QR code for a Gravatar profile
    question: Can I generate a scannable QR code for a user's Gravatar profile?
  phrasing_ops: 1
  slug: gravatar-qr-code-api
artifact_total: 40
collections:
- collection_type: open
  name: Gravatar Public avatars API
  slug: open-gravatar-avatars-api
- collection_type: open
  name: Gravatar Public avatars experimental API
  slug: open-gravatar-experimental-api
- collection_type: open
  name: Gravatar Public avatars profiles API
  slug: open-gravatar-profiles-api
- collection_type: open
  name: Gravatar Public avatars qr-code API
  slug: open-gravatar-qr-code-api
common:
- group: commercial
  href: https://artifacts.apis.io/gravatar/plans/plans.yml
  title: ''
  type: Plans
  url: plans/plans.yml
- group: operate
  href: https://artifacts.apis.io/gravatar/rate-limits/rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/gravatar/finops/finops.yml
  title: ''
  type: FinOps
  url: finops/finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.gravatar.com/
- group: agent
  href: https://artifacts.apis.io/gravatar/agentic-access/gravatar-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gravatar-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/gravatar/security/gravatar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gravatar-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/gravatar/authentication/gravatar-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gravatar-authentication.yml
- group: auth
  href: https://artifacts.apis.io/gravatar/scopes/gravatar-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/gravatar-scopes.yml
- group: start
  title: ''
  type: Portal
  url: https://docs.gravatar.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.gravatar.com/api/
- group: docs
  title: ''
  type: OpenAPI
  url: https://api.gravatar.com/v3/openapi
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.gravatar.com/rest/getting-started/
- group: auth
  title: ''
  type: Authentication
  url: https://docs.gravatar.com/rest/getting-started/#authentication
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.gravatar.com/general/pricing/
- group: operate
  title: ''
  type: Status
  url: http://status.automattic.com/9931/136545/Gravatar
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Automattic/gravatar
- group: build
  title: ''
  type: AndroidSDK
  url: https://docs.gravatar.com/sdk/android/
- group: build
  title: ''
  type: iOSSDK
  url: https://docs.gravatar.com/sdk/ios/
- group: other
  title: ''
  type: APIExplorer
  url: https://docs.gravatar.com/api/explorer/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gravatar.com/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gravatar.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://blog.gravatar.com/feed/
- group: commercial
  href: https://artifacts.apis.io/gravatar/terms/gravatar-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/gravatar-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/gravatar/eligibility/gravatar-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/gravatar-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/gravatar/data-license/gravatar-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/gravatar-data-license.yml
created: '2026-06-13'
description: Gravatar (Globally Recognized Avatar) is a service that provides universally recognized avatars and rich identity profiles tied to email addresses via SHA256 hash. Developers can fetch user avatars, profile information, verified social accounts, and identity data using a REST API with API key or OAuth authentication. The service offers both a public avatar CDN (no auth required) and a REST API (v3) for profiles, avatar management, QR codes, and verified account lookups.
examples:
- key_count: 7
  name: Associatedemail
  slug: associatedEmail
- key_count: 7
  name: Deleteavatar
  slug: deleteAvatar
- key_count: 7
  name: Getavatars
  slug: getAvatars
- key_count: 8
  name: Getprofile
  slug: getProfile
- key_count: 7
  name: Getprofilebyid
  slug: getProfileById
- key_count: 7
  name: Getqrcodebysha256Hash
  slug: getQrCodeBySha256Hash
- key_count: 7
  name: Getverifiedaccountservices
  slug: getVerifiedAccountServices
- key_count: 7
  name: Searchprofilesbyverifiedaccount
  slug: searchProfilesByVerifiedAccount
- key_count: 7
  name: Setemailavatar
  slug: setEmailAvatar
- key_count: 7
  name: Updateavatar
  slug: updateAvatar
- key_count: 8
  name: Updateprofile
  slug: updateProfile
- key_count: 8
  name: Uploadavatar
  slug: uploadAvatar
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/gravatar.png
json_schemas:
- name: AssociatedResponse
  property_count: 1
  slug: associatedresponse
- name: Avatar
  property_count: 6
  slug: avatar
- name: CryptoWalletAddress
  property_count: 2
  slug: cryptowalletaddress
- name: Error
  property_count: 2
  slug: error
- name: GalleryImage
  property_count: 2
  slug: galleryimage
- name: Interest
  property_count: 3
  slug: interest
- name: Language
  property_count: 4
  slug: language
- name: Link
  property_count: 2
  slug: link
- name: Profile
  property_count: 31
  slug: profile
- name: Rating
  property_count: 0
  slug: rating
- name: VerifiedAccount
  property_count: 5
  slug: verifiedaccount
jsonld:
- class_count: 0
  name: context Context
  property_count: 40
  slug: context
layout: provider
modified: '2026-06-13'
name: Gravatar
nav: Providers
network: true
overview: 'Gravatar publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Avatars API, Experimental API, Profiles API, and 1 more. Tagged areas include Avatars, Identity, Profiles, Social, and Image.


  The Gravatar catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Gravatar''s developer surface includes authentication, developer portal, documentation, getting-started guide, pricing, status page, engineering blog, and 18 more developer resources.'
plans:
- name: Plans
  plan_count: 2
  slug: plans
random_paper: 16
rate_limits:
- limit_count: 2
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Gravatar — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: gravatar-jsonschema-spectral-rules
scopes:
- name: Gravatar Scopes
  scope_count: 3
  slug: gravatar-scopes
  summary_line: 3 scopes · implicit
score:
  band: developing
  composite: 43.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.88
      facet: regulatory
      mean: 15.1
      score: 27.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.5
  coverage:
    artifact_dirs: 28
    catalog_earned: 52.3
    catalog_earned_first_party: 0.0
    catalog_gap: 62.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 9.8
    contract_quality: 68.7
    developer_ergonomics: 44.2
    discoverability: 73.2
    operational_transparency: 14.3
  previous_composite: 43.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/gravatar/gravatar-2026-08-17T083454.png
security:
- kind: authentication
  name: Gravatar Authentication
  slug: gravatar-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Gravatar Domain Security
  slug: gravatar-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gravatar
tags:
- Avatars
- Identity
- Profiles
- Social
- Image
- GraphQL
- REST
website: https://www.gravatar.com/
---
