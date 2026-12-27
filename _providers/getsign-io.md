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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for GetSign document workflow integration.
  name: GetSign API
  slug: getsign-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/getsign-io/plans/getsign-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getsign-io-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://getsign.io/trust/
- group: auth
  href: https://artifacts.apis.io/getsign-io/authentication/getsign-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/getsign-io-authentication.yml
- group: agent
  href: https://artifacts.apis.io/getsign-io/llms/getsign-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getsign-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/getsign-io/well-known/getsign-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getsign-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/getsign-io/hosts/getsign-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getsign-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/getsign-io/vendors/getsign-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getsign-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getsign.io/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getsign.io/privacy-policy/
- group: docs
  title: ''
  type: Documentation
  url: https://getsign.io/mcp/docs/
- group: operate
  title: ''
  type: ChangeLog
  url: https://getsign.io/releases/
- group: company
  title: ''
  type: Blog
  url: https://getsign.io/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://getsign.io/getting-started/collect-form-responses-using-sharable-online-forms
- group: auth
  href: https://artifacts.apis.io/getsign-io/security/getsign-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/getsign-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/getsign-io/security/getsign-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getsign-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getsign.io/
created: '2026-11-10'
description: GetSign provides an end-to-end AI-powered document workflow integrated with monday.com, enabling creation, generation, signing, tracking, and governance of documents. It offers multiple pricing tiers, including a free trial, and supports eSignature compliance and advanced workflow automation for businesses.
image: https://getsign.io/wp-content/uploads/2026/09/GetSign-Your-end-to-end-AI-document-workflow-on-monday.com-OG-Image.png
layout: provider
modified: '2026-11-10'
name: GetSign
nav: Providers
network: true
overview: 'GetSign is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Document Management, E-Signature, Artificial Intelligence, monday.com Integration, and Software-as-a-Service.


  GetSign''s developer surface includes authentication, documentation, changelog, engineering blog, getting-started guide, and 11 more developer resources.'
plans:
- name: GetSign Plans Pricing
  plan_count: 6
  slug: getsign-io-plans-pricing
random_paper: 14
score:
  band: thin
  composite: 26.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 26.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.67
  coverage:
    artifact_dirs: 12
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 64.3
    operational_transparency: 14.3
  previous_composite: 26.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/getsign-io/getsign-io-2026-12-08T212207.png
security:
- kind: authentication
  name: GetSign Authentication
  slug: getsign-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: GetSign Domain Security
  slug: getsign-io-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: GetSign Trust Center
  slug: getsign-io-trust-center
  summary_line: ISO 27001, HIPAA, GDPR
slug: getsign-io
tags:
- Document Management
- E-Signature
- Artificial Intelligence
- monday.com Integration
- Software-as-a-Service
website: https://getsign.io/
---
