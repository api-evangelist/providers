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
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/useretainer-com/llms/useretainer-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/useretainer-com-llms.txt
- group: other
  href: https://artifacts.apis.io/useretainer-com/hosts/useretainer-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/useretainer-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/useretainer-com/vendors/useretainer-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/useretainer-com-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://useretainer.com/blog/pricing/
- group: auth
  href: https://artifacts.apis.io/useretainer-com/security/useretainer-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/useretainer-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://useretainer.com/
- group: company
  title: ''
  type: Blog
  url: https://useretainer.com/blog/
- group: company
  title: ''
  type: About
  url: https://useretainer.com/about/
- group: operate
  title: ''
  type: Contact
  url: https://useretainer.com/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://useretainer.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://useretainer.com/privacy/
coverage:
  checked: '2026-11-27'
  detail: The provider's documentation pages are HTML only and no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found.
  evidence:
  - status: 404
    url: https://api.useretainer.com/openapi.json
  - status: 404
    url: https://api.useretainer.com/openapi.yaml
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-27'
description: Useretainer provides a consulting-focused CRM platform that helps independent consultants and fractional executives manage client relationships, retainers, projects, invoicing, and renewals. The service offers tools such as a consulting rate calculator, profit calculators, proposal generators, and calendar integration, aiming to prevent client slip-ups and streamline business operations. It is currently in beta with a free signup and no credit card required.
image: https://useretainer.com/assets/og-image.png
layout: provider
modified: '2026-11-27'
name: Useretainer
nav: Providers
network: true
overview: 'Useretainer is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include CRM, Consulting, Software-as-a-Service, Retainer, and Productivity.


  Useretainer''s developer surface includes pricing, engineering blog, and 9 more developer resources.'
random_paper: 35
score:
  band: minimal
  composite: 10.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 11.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.44
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 10.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Useretainer Domain Security
  slug: useretainer-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: useretainer-com
tags:
- CRM
- Consulting
- Software-as-a-Service
- Retainer
- Productivity
website: https://useretainer.com/
---
