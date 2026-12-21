---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.9
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Signeasy Agentic Access
  operation_count: 12
  slug: signeasy-agentic-access
  summary_line: 12 operations · 7 acting
api_count: 1
apis:
- baseURL: https://api.signeasy.com/v3
  baseurl_source: declared
  description: Embedded signing and sending flows for iframes and pop-ups.
  name: Signeasy Embedded API
  phrasing_intents:
  - id: fetchEmbeddedSendingUrl
    intent: Get a URL to send a document in an iframe
    question: How do I let a user prepare and send a document for signature from inside my app?
  - id: cancelEmbeddedSignatureRequest
    intent: Cancel an embedded signature request
    question: How do I cancel an embedded signature request before it's signed?
  - id: fetchEmbeddedSigningUrl
    intent: Get a signing URL for a recipient
    question: How do I get a per-recipient signing link for an embedded signature request?
  phrasing_ops: 3
  slug: signeasy-embedded-api
- baseURL: https://api.signeasy.com/v3
  baseurl_source: declared
  description: Signature requests composed of originals and templates.
  name: Signeasy Envelopes API
  phrasing_intents:
  - id: createEnvelope
    intent: Send a signature request
    question: How do I send a document out for signature?
  - id: getEnvelope
    intent: Check an envelope's status
    question: Has the envelope been signed yet?
  - id: cancelEnvelope
    intent: Cancel an envelope
    question: Can I void a signature request I sent out?
  - id: cancelSignatureRequest
    intent: Cancel a legacy signature request
    question: How do I cancel a single-document signature request by its request id?
  - id: downloadSignedFile
    intent: Download a signed file from an envelope
    question: How do I download the signed copy of a document in an envelope?
  phrasing_ops: 5
  slug: signeasy-envelopes-api
- baseURL: https://api.signeasy.com/v3
  baseurl_source: declared
  description: Master documents used to build signature requests.
  name: Signeasy Originals API
  phrasing_intents:
  - id: uploadOriginal
    intent: Upload a master document for signing
    question: How do I upload a master document to send signature requests?
  phrasing_ops: 1
  slug: signeasy-originals-api
- baseURL: https://api.signeasy.com/v3
  baseurl_source: declared
  description: Reusable documents with predefined roles and merge fields.
  name: Signeasy Templates API
  phrasing_intents:
  - id: updateTemplate
    intent: Update a template
    question: How do I change the fields or settings of an existing template?
  - id: fetchEmbeddedTemplateCreateUrl
    intent: Get a link to create a template in an iframe
    question: How do I let users create or edit a template inside my own app?
  phrasing_ops: 2
  slug: signeasy-templates-api
- baseURL: https://api.signeasy.com/v3
  baseurl_source: declared
  description: Authenticated account details and envelope credits.
  name: Signeasy Users API
  phrasing_intents:
  - id: fetchUser
    intent: Get my own user details
    question: How many envelope credits do I have left?
  phrasing_ops: 1
  slug: signeasy-users-api
artifact_total: 19
collections:
- collection_type: open
  name: Signeasy Embedded API
  slug: open-signeasy-embedded-api
- collection_type: open
  name: Signeasy Embedded Envelopes API
  slug: open-signeasy-envelopes-api
- collection_type: open
  name: Signeasy Embedded Originals API
  slug: open-signeasy-originals-api
- collection_type: open
  name: Signeasy Embedded Templates API
  slug: open-signeasy-templates-api
- collection_type: open
  name: Signeasy Embedded Users API
  slug: open-signeasy-users-api
- collection_type: open
  name: Signeasy API v3
  slug: open-signeasy
common:
- group: other
  href: https://artifacts.apis.io/signeasy/capabilities/signeasy-capability-edges.yml
  title: Signeasy Business Capability Map
  type: CapabilityMap
  url: capabilities/signeasy-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/signeasy/agentic-access/signeasy-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/signeasy-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/signeasy/security/signeasy-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/signeasy-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/signeasy/security/signeasy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/signeasy-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/signeasy/authentication/signeasy-authentication.yml
  title: ''
  type: Authentication
  url: authentication/signeasy-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/signeasy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/signeasy
- group: company
  title: ''
  type: Website
  url: https://signeasy.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.signeasy.com/
- group: commercial
  href: https://artifacts.apis.io/signeasy/plans/signeasy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/signeasy-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/signeasy/rate-limits/signeasy-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/signeasy-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/signeasy/finops/signeasy-finops.yml
  title: ''
  type: FinOps
  url: finops/signeasy-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://signeasy.com/blog/
- group: other
  href: https://artifacts.apis.io/signeasy/compliance/signeasy-compliance.yml
  title: ''
  type: Attestations
  url: compliance/signeasy-compliance.yml
created: '2026-07-03'
description: Signeasy is an eSignature and intelligent contract management platform used by tens of thousands of businesses to sign, send, and manage documents. The Signeasy API (v3) is a RESTful eSignature API that lets developers send documents for signature (envelopes), embed signing and sending flows directly inside their own web and mobile apps via iframes, manage reusable templates with merge fields, upload original documents, and receive real-time signature lifecycle notifications through webhooks. All endpoints are served from https://api.signeasy.com/v3 and authenticated with OAuth 2.0 Bearer access tokens (sandbox and live).
finops:
- has_sources: true
  method: generated
  name: Signeasy Finops
  primary_unit: ''
  service_category: Business Applications and eSignature
  slug: signeasy-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/signeasy.png
layout: provider
modified: '2026-07-03'
name: Signeasy
nav: Providers
network: true
overview: 'Signeasy publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Embedded API, Envelopes API, Originals API, and 2 more. Tagged areas include E-Signature, Documents, Contract Management, Embedded Signing, and Templates.


  The Signeasy catalog on APIs.io includes 1 Spectral governance ruleset.


  Signeasy''s developer surface includes authentication, documentation, engineering blog, and 11 more developer resources.'
plans:
- name: Signeasy Plans Pricing
  plan_count: 4
  slug: signeasy-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 5
  name: Signeasy Rate Limits
  slug: signeasy-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Signeasy API Rules
  rule_count: 61
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 1
  slug: signeasy-rules
score:
  band: thin
  composite: 27.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.17
  coverage:
    artifact_dirs: 19
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.3
  facets:
    access_clarity: 17.0
    contract_governance: 13.6
    contract_quality: 32.4
    developer_ergonomics: 31.4
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 26.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/signeasy/signeasy-2026-09-02T155433.png
security:
- kind: authentication
  name: Signeasy Authentication
  slug: signeasy-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Signeasy Domain Security
  slug: signeasy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Signeasy Trust Center
  slug: signeasy-trust-center
  summary_line: SOC 2, HIPAA, GDPR
slug: signeasy
tags:
- E-Signature
- Documents
- Contract Management
- Embedded Signing
- Templates
- Webhook
website: https://signeasy.com/
---
