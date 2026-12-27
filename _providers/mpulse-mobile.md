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
- description: API reference for mPulse Mobile, documented at the developer portal.
  name: mPulse Mobile API
  slug: mpulse-mobile-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/mpulse-mobile/llms/mpulse-mobile-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mpulse-mobile-llms.txt
- group: agent
  href: https://artifacts.apis.io/mpulse-mobile/well-known/mpulse-mobile-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mpulse-mobile-well-known.yml
- group: other
  href: https://artifacts.apis.io/mpulse-mobile/hosts/mpulse-mobile-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mpulse-mobile-hosts.yml
- group: other
  href: https://artifacts.apis.io/mpulse-mobile/vendors/mpulse-mobile-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/mpulse-mobile-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mpulse.com/terms-of-use/
- group: start
  title: ''
  type: SignUp
  url: https://mpulse.com/register-as-a-developer/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mpulse.com/privacy/
- group: company
  title: ''
  type: Blog
  url: https://mpulse.com/resources/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.mpulsemobile.com/
- group: auth
  href: https://artifacts.apis.io/mpulse-mobile/security/mpulse-mobile-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mpulse-mobile-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mpulsemobile.com
coverage:
  checked: '2026-12-22'
  detail: Docs are publicly available but no OpenAPI/AsyncAPI/GraphQL spec was found at common spec URLs.
  evidence:
  - status: 404
    url: https://docs.mpulsemobile.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-22'
description: mPulse Mobile provides digital health engagement solutions, offering a suite of products such as health portals, core communications, rich communication services, content hub, and predictive analytics. Their platform enables healthcare plans and providers to engage members, improve outcomes, and streamline communications while ensuring HIPAA compliance and HITRUST certification. Founded to empower consumers in managing their health, mPulse serves insurers, TPAs, and health systems across the United States.
image: https://mpulse.com/wp-content/uploads/2024/07/mpulse.jpg
layout: provider
modified: '2026-12-22'
name: mPulse Mobile
nav: Providers
network: true
overview: 'mPulse Mobile is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health Tech, Digital Health, Engagement, and HIPAA.


  mPulse Mobile''s developer surface includes signup flow, engineering blog, documentation, and 8 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 14.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 12.1
      score: 13.1
      weight: 0.15
    base: 14.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.44
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 0.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: mPulse Mobile Domain Security
  slug: mpulse-mobile-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mpulse-mobile
tags:
- Company
- Health Tech
- Digital Health
- Engagement
- HIPAA
- HITRUST
website: https://mpulsemobile.com
---
