---
access_model:
  confidence: high
  label: Contract only
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans/transunion-plans-pricing.yml
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: TransUnion's API products for credit reporting, identity verification, fraud prevention and consumer risk decisioning. Access requires a business agreement with TransUnion and credentials issued by an
  name: TransUnion Global Developer Portal
  slug: global-developer-portal
- description: Device recognition and fraud signals, formerly iovation FraudForce. Mobile SDKs collect a device "blackbox" that is submitted to a risk check from your servers. The API host api.iovation.com is behind
  name: TransUnion TruValidate Device Risk
  slug: truvalidate-device-risk
- baseURL: https://{hostname}:{port}/{optionalRoutingPath}
  baseurl_source: declared
  description: 'This API endpoint uses the following data elements (''required'' elements identified) in the REQUEST to create a SIP Identity header. Based on the HTTP header of ''Content-Type'' (e.g. json, text/plain), '
  name: TransUnion Authentication Service API
  phrasing_intents:
  - id: authn/identityj-j
    intent: Generate a JSON SIP Identity header
    question: How do I generate a SIP Identity header for a caller ID verification request?
  - id: authn/identitys-j
    intent: Create a SIP identity with caller name over JSON
    question: Can I send a SIP INVITE with a caller name in JSON for identity authentication?
  - id: authn/identitys-s
    intent: Generate a text SIP Identity header with full SIP INVITE
    question: Is there a text response that includes the full SIP INVITE with embedded Identity headers?
  - id: authn/identitymps
    intent: Generate a text SIP Identity header from multipart
    question: Can I send a multipart message and get a text Identity header back?
  - id: authn/identitympj
    intent: Generate a JSON SIP Identity header from multipart
    question: Can I send a multipart message and get a JSON Identity header back?
  phrasing_ops: 5
  slug: transunion-authentication-service-api
- baseURL: https://{hostname}:{port}/{optionalRoutingPath}
  baseurl_source: declared
  description: Used to construct a PASSporT "shaken" JSON Web Token, a PASSporT "div" JSON Web Token or a PASSporT "rph" JSON Web Token. Also, referred to as the Secure Telephone Identity Authentication Service (STI
  name: TransUnion Signing API
  phrasing_intents:
  - id: signingPOST
    intent: Sign a call authentication request
    question: How do I sign a call authentication request for a VoLTE call?
  phrasing_ops: 1
  slug: transunion-signing-api
- baseURL: https://{hostname}:{port}/{optionalRoutingPath}
  baseurl_source: declared
  description: Used to verify one or more PASSporT JSON Web Tokens (or Identity headers). Also, referred to as the STI Verification Service (STI-VS).
  name: TransUnion Verification API
  phrasing_intents:
  - id: verificationPost
    intent: Verify a caller with STI-VS
    question: Can I verify a caller's identity with the STI-VS verification request?
  phrasing_ops: 1
  slug: transunion-verification-api
- baseURL: https://{hostname}:{port}/{optionalRoutingPath}
  baseurl_source: declared
  description: Currently, a RESTful API client is required to provide an 'apiKey' query parameter with a pre-provisioned value to access API calls that are restricted. If the 'apiKey' parameter is not specified, the
  name: TransUnion Verification Service API
  phrasing_intents:
  - id: verify/identityj-j
    intent: Verify SIP Identity headers in JSON
    question: Can I verify SIP Identity headers from a SIP INVITE in JSON format?
  - id: verify/identitys-j
    intent: Verify SIP Identity headers in text
    question: Can I verify SIP Identity headers from a SIP INVITE in text format?
  - id: verify/identitys-s
    intent: Verify SIP Identity headers and return full SIP INVITE
    question: Can I verify SIP Identity headers and get the full SIP INVITE back?
  phrasing_ops: 3
  slug: transunion-verification-service-api
- baseURL: https://{hostname}:{port}/{optionalRoutingPath}
  baseurl_source: declared
  description: The Verification Service with Call Validation Treatment (CVT) API from TransUnion — 1 operation(s) for verification service with call validation treatment (cvt).
  name: TransUnion Verification Service with Call Validation Treatment (CVT) API
  phrasing_intents:
  - id: verify/identitycvt
    intent: Verify caller identity headers in a SIP INVITE
    question: How do I check whether the caller's identity headers in a SIP INVITE are valid?
  phrasing_ops: 1
  slug: transunion-verification-service-with-call-validation-treatment-cvt-api
artifact_total: 17
collections:
- collection_type: open
  name: 3GPP-based Call Authentication APIs
  slug: open-transunion-trucontact-3gpp-call-authentication
- collection_type: open
  name: STIR/SHAKEN Authentication & Verification Service APIs
  slug: open-transunion-trucontact-tcs-shaken
common:
- group: other
  href: https://artifacts.apis.io/transunion/capabilities/transunion-capability-edges.yml
  title: TransUnion Business Capability Map
  type: CapabilityMap
  url: capabilities/transunion-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/transunion/overlays/transunion-trucontact-tcs-shaken-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/transunion-trucontact-tcs-shaken-overlay.yaml
- group: other
  href: https://artifacts.apis.io/transunion/overlays/transunion-trucontact-3gpp-call-authentication-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/transunion-trucontact-3gpp-call-authentication-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/transunion/security/transunion-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/transunion-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/transunion/security/transunion-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/transunion-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://hackerone.com/transunion
- group: auth
  href: https://artifacts.apis.io/transunion/authentication/transunion-authentication.yml
  title: ''
  type: Authentication
  url: authentication/transunion-authentication.yml
- group: design
  href: https://artifacts.apis.io/transunion/errors/transunion-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/transunion-problem-types.yml
- group: design
  href: https://artifacts.apis.io/transunion/conventions/transunion-conventions.yml
  title: ''
  type: Conventions
  url: conventions/transunion-conventions.yml
- group: design
  href: https://artifacts.apis.io/transunion/conformance/transunion-conformance.yml
  title: ''
  type: Conformance
  url: conformance/transunion-conformance.yml
- group: design
  href: https://artifacts.apis.io/transunion/lifecycle/transunion-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/transunion-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/transunion/data-model/transunion-data-model.yml
  title: ''
  type: DataModel
  url: data-model/transunion-data-model.yml
- group: build
  href: https://artifacts.apis.io/transunion/packages/transunion-packages.yml
  title: ''
  type: Packages
  url: packages/transunion-packages.yml
- group: build
  href: https://artifacts.apis.io/transunion/packages/transunion-packages.yml
  title: ''
  type: SDKs
  url: packages/transunion-packages.yml
- group: agent
  href: https://artifacts.apis.io/transunion/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/transunion/llms/transunion-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/transunion-llms.txt
- group: commercial
  href: https://artifacts.apis.io/transunion/plans/transunion-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/transunion-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/transunion/rate-limits/transunion-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/transunion-rate-limits.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/neustar
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/transunion
- group: company
  title: ''
  type: Website
  url: https://www.transunion.com/
- group: other
  title: ''
  type: Business
  url: https://www.transunion.com/business
- group: other
  title: ''
  type: Solutions
  url: https://www.transunion.com/solutions
- group: company
  title: ''
  type: News
  url: https://newsroom.transunion.com/
- group: company
  title: ''
  type: Investors
  url: https://investors.transunion.com/
- group: company
  title: ''
  type: Careers
  url: https://careers.transunion.com/
- group: company
  title: ''
  type: About
  url: https://www.transunion.com/about-us
- group: company
  title: ''
  type: Blog
  url: https://newsroom.transunion.com/feed/
created: '2026-05-05'
description: A global information and insights company providing credit reporting, risk, fraud, and identity solutions. One of the three largest consumer credit bureaus in the United States, serving businesses and consumers across multiple international markets. Its credit and TruValidate decisioning APIs are contract-gated, but its TruContact Trusted Call Solutions business — acquired with Neustar in December 2021 — publishes an open, MIT-licensed OpenAPI for the STIR/SHAKEN call authentication and verification service.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/transunion.png
layout: provider
modified: '2026-08-13'
name: TransUnion
nav: Providers
network: true
overview: 'TransUnion publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Authentication Service API, Signing API, Verification API, and 4 more. Tagged areas include Finance, Credit Reporting, Risk Management, Identity, and Fraud Prevention.


  The TransUnion catalog on APIs.io includes 1 Spectral governance ruleset.


  TransUnion''s developer surface includes authentication, product news, engineering blog, and 25 more developer resources.'
plans:
- name: TransUnion Plans Pricing
  plan_count: 0
  slug: transunion-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 0
  name: TransUnion Rate Limits
  slug: transunion-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: TransUnion API Rules
  rule_count: 49
  severity_counts:
    error: 39
    hint: 0
    info: 6
    warn: 4
  slug: transunion-rules
score:
  band: thin
  composite: 28.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.03
      facet: regulatory
      mean: 20.4
      score: 20.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.9
  coverage:
    artifact_dirs: 26
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 47.6
    developer_ergonomics: 39.0
    discoverability: 58.9
    operational_transparency: 14.3
  previous_composite: 28.9
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 20.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/transunion/transunion-2026-06-20T195631.png
security:
- kind: authentication
  name: TransUnion Authentication
  slug: transunion-authentication
  summary_line: apiKey/ip-allowlist/mutualTLS · 3 schemes
- kind: domain-security
  name: TransUnion Domain Security
  slug: transunion-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: TransUnion Vulnerability Disclosure
  slug: transunion-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
skill_count: 2
skills:
- name: Sign an outbound call with a SHAKEN PASSporT
  slug: transunion-sign-outbound-call
  url: https://artifacts.apis.io/transunion/skills/transunion-sign-outbound-call.md
- name: Verify an inbound call and apply Call Validation Treatment
  slug: transunion-verify-inbound-call
  url: https://artifacts.apis.io/transunion/skills/transunion-verify-inbound-call.md
slug: transunion
tags:
- Finance
- Credit Reporting
- Risk Management
- Identity
- Fraud Prevention
- Marketing
- Telecommunications
- Call Authentication
- STIR/SHAKEN
website: https://www.transunion.com/
---
