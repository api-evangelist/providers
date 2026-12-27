---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 29.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for The Service Marketing Guys platform, as described on the Pricing page.
  name: Service Marketing API
  slug: service-marketing-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/theservicemarketingguys-com/plans/theservicemarketingguys-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/theservicemarketingguys-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/theservicemarketingguys-com/llms/theservicemarketingguys-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/theservicemarketingguys-com-llms.txt
- group: other
  href: https://artifacts.apis.io/theservicemarketingguys-com/a2a/theservicemarketingguys-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/theservicemarketingguys-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/theservicemarketingguys-com/well-known/theservicemarketingguys-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/theservicemarketingguys-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/theservicemarketingguys-com/hosts/theservicemarketingguys-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/theservicemarketingguys-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/theservicemarketingguys-com/vendors/theservicemarketingguys-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/theservicemarketingguys-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.theservicemarketingguys.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.theservicemarketingguys.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.theservicemarketingguys.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.theservicemarketingguys.com/blog
- group: auth
  href: https://artifacts.apis.io/theservicemarketingguys-com/security/theservicemarketingguys-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/theservicemarketingguys-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://theservicemarketingguys.com/
coverage:
  checked: '2026-11-27'
  detail: Pricing page lists API but no OpenAPI or other machine‑readable contract is available.
  evidence:
  - status: 200
    url: https://www.theservicemarketingguys.com/pricing
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: The Service Marketing Guys provides custom marketing and software solutions for home service companies and repair shops. Their platform offers advanced technology and direct access to the people behind the service, aiming to help businesses grow through tailored marketing strategies and integrated software tools.
image: https://www.theservicemarketingguys.com/og/platform-service-loop.jpg
layout: provider
modified: '2026-11-26'
name: The Service Marketing Guys
nav: Providers
network: true
overview: 'The Service Marketing Guys is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Marketing, Home Services, and Service Business Software.


  The Service Marketing Guys'' developer surface includes pricing, engineering blog, and 10 more developer resources.'
plans:
- name: The Service Marketing Guys Plans Pricing
  plan_count: 1
  slug: theservicemarketingguys-com-plans-pricing
random_paper: 16
score:
  band: emerging
  composite: 14.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 15.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.93
  coverage:
    artifact_dirs: 14
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 66.1
    operational_transparency: 0.0
  previous_composite: 14.9
  provenance:
    conformance: unknown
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
  name: The Service Marketing Guys Domain Security
  slug: theservicemarketingguys-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: theservicemarketingguys-com
tags:
- Marketing
- Home Services
- Service Business Software
website: https://theservicemarketingguys.com/
---
