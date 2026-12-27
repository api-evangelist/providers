---
access_model:
  confidence: low
  gated: partner
  gated_source:
  - apis
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: Partner API for generating and retrieving Trupanion pet insurance quotes (species, breed, age, location, and coverage inputs) so partners can surface a monthly premium in their own enrollment flow. Na
  name: Trupanion Quotes API
  provenance: modeled
  slug: trupanion-quotes-api
- description: 'Partner API for converting a quote into an active Trupanion policy - submitting pet, owner, and payment details to enroll a member and bind coverage. Named as a partner product on Trupanion''s sandbox '
  name: Trupanion Enrollments API
  provenance: modeled
  slug: trupanion-enrollments-api
- description: Partner API for retrieving Trupanion offers and promotional coverage programs (for example, breeder, shelter, and retail partner offers) that a partner can present to a pet owner. Named as a partner p
  name: Trupanion Offers API
  provenance: modeled
  slug: trupanion-offers-api
- description: Software integration behind Trupanion's VetDirectPay - the patented ability to submit a treatment invoice and pay the veterinary hospital directly at checkout, often before the pet owner leaves the ex
  name: Trupanion Vet Portal / VetDirectPay Integration
  provenance: modeled
  slug: trupanion-vet-portal-directpay-api
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/trupanion/security/trupanion-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trupanion-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/trupanion
- group: company
  title: ''
  type: Website
  url: https://www.trupanion.com/
- group: docs
  title: ''
  type: Documentation
  url: https://api-documentation.trupanion.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://sandbox-trupanionapi.developer.azure-api.net/getting-started
- group: company
  title: ''
  type: PartnerProgram
  url: https://www.trupanion.com/about/partner-with-trupanion
- group: start
  title: ''
  type: SignUp
  url: https://sandbox-trupanionapi.developer.azure-api.net/signin
created: '2026-07-03'
description: Trupanion is a pet medical insurance provider for cats and dogs, best known for its patented software that pays participating veterinary hospitals directly at checkout (VetDirectPay) rather than reimbursing pet owners after the fact. Trupanion operates a partner developer portal (Azure API Management) that exposes Partner APIs for Quotes, Enrollments, and Offers, plus a Vet Portal / VetDirectPay integration used by veterinary practice management systems such as ezyVet, IDEXX, and DaySmart Vet. API access is gated - partners must be approved through Trupanion's Partner Program and are issued OAuth client credentials (client ID and client secret) plus a subscription key; the endpoint reference is not publicly published. The APIs listed here are modeled from Trupanion's public partner and portal materials, not from an openly documented API reference.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/trupanion.png
layout: provider
modified: '2026-07-03'
name: Trupanion
nav: Providers
network: true
overview: 'Trupanion is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Pet Insurance, Insurance, Veterinary, Insurtech, and Direct Pay.


  Trupanion''s developer surface includes documentation, getting-started guide, signup flow, and 4 more developer resources.'
random_paper: 32
score:
  band: minimal
  composite: 8.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.19
      facet: regulatory
      mean: 16.6
      score: 2.0
      weight: 0.15
    base: 10.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.5
  coverage:
    artifact_dirs: 4
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 62.5
    operational_transparency: 0.0
  previous_composite: 8.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 2.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/trupanion/trupanion-2026-09-02T164409.png
security:
- kind: domain-security
  name: Trupanion Domain Security
  slug: trupanion-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: trupanion
tags:
- Pet Insurance
- Insurance
- Veterinary
- Insurtech
- Direct Pay
- Partner API
website: https://www.trupanion.com/
---
