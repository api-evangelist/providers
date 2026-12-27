---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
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
api_count: 0
artifact_total: 2
common:
- group: auth
  title: ''
  type: Compliance
  url: https://www.integuru.com/trust
- group: agent
  href: https://artifacts.apis.io/integuru/llms/integuru-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/integuru-llms.txt
- group: other
  href: https://artifacts.apis.io/integuru/hosts/integuru-hosts.yml
  title: ''
  type: Hosts
  url: hosts/integuru-hosts.yml
- group: other
  href: https://artifacts.apis.io/integuru/vendors/integuru-vendors.yml
  title: ''
  type: Vendors
  url: vendors/integuru-vendors.yml
- group: auth
  href: https://artifacts.apis.io/integuru/security/integuru-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/integuru-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/integuru/security/integuru-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/integuru-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.integuru.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.integuru.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://www.integuru.com/platform-api-guides
- group: start
  title: ''
  type: GettingStarted
  url: https://www.integuru.com/#pricing
- group: operate
  title: ''
  type: Support
  url: https://www.integuru.com/faq
- group: commercial
  title: ''
  type: Pricing
  url: https://www.integuru.com/#pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.integuru.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.integuru.com/privacy
- group: commercial
  href: https://artifacts.apis.io/integuru/terms/integuru-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/integuru-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/integuru/privacy/integuru-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/integuru-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/integuru/compliance/integuru-compliance.yml
  title: ''
  type: Attestations
  url: compliance/integuru-compliance.yml
- group: other
  href: https://artifacts.apis.io/integuru/eligibility/integuru-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/integuru-eligibility.yml
coverage:
  checked: '2026-10-18'
  detail: No API documentation or OpenAPI spec found at known hosts.
  evidence:
  - status: 404
    url: https://api.integuru.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-10-17'
description: Integuru provides a platform that generates production‑ready APIs for websites and web systems without using browser automation or traditional RPA. Backed by Y Combinator, it powers over 10 million API calls monthly, offering fast, reliable, high‑throughput integrations across industries such as AI, healthcare, finance, logistics, and more. Users can start for free via a CLI or the web UI, and the service includes authentication support, auto‑healing, and 24/7 on‑call maintenance.
image: https://www.integuru.com/opengraph-image-20260525-v2
layout: provider
modified: '2026-10-17'
name: Integuru
nav: Providers
network: true
overview: 'Integuru is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, API Generation, Automation, Integration, and Y Combinator.


  Integuru''s developer surface includes documentation, API reference, getting-started guide, support, pricing, and 13 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 20.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 20.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.54
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 26.7
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 20.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/integuru/integuru-2026-11-03T133917.png
security:
- kind: domain-security
  name: Integuru Domain Security
  slug: integuru-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Integuru Trust Center
  slug: integuru-trust-center
  summary_line: HIPAA, GDPR
slug: integuru
tags:
- Company
- API Generation
- Automation
- Integration
- Y Combinator
website: https://www.integuru.com/
---
