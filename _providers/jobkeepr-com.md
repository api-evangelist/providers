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
- description: Jobkeepr provides field service management APIs, but no machine‑readable contract was found.
  name: Jobkeepr API
  slug: api
artifact_total: 3
common:
- group: commercial
  title: ''
  type: TermsOfService
  url: https://jobkeepr.com/terms
- group: commercial
  href: https://artifacts.apis.io/jobkeepr-com/plans/jobkeepr-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/jobkeepr-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/jobkeepr-com/llms/jobkeepr-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jobkeepr-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/jobkeepr-com/well-known/jobkeepr-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/jobkeepr-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/jobkeepr-com/hosts/jobkeepr-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jobkeepr-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/jobkeepr-com/vendors/jobkeepr-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/jobkeepr-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://jobkeepr.com/login
- group: auth
  href: https://artifacts.apis.io/jobkeepr-com/security/jobkeepr-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jobkeepr-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jobkeepr.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://jobkeepr.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://jobkeepr.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://jobkeepr.com/privacy-policy
coverage:
  checked: '2026-11-13'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL spec could be retrieved from the provider's hosts.
  evidence:
  - status: 404
    url: https://api.jobkeepr.com/openapi.json
  - status: 200
    url: https://jobkeepr.com/.well-known/oauth-protected-resource
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-12'
description: Jobkeepr provides a field service management platform for contractors, handymen, plumbers, HVAC technicians, and other trade professionals. It offers scheduling, invoicing, job tracking, CRM, profit analytics, and AI-powered assistance via an MCP server. The SaaS solution aims to streamline operations, improve cash flow, and reduce administrative overhead for small crews, with pricing starting at $39 per month plus $10 per additional user.
image: https://jobkeepr.com/og-image.png
layout: provider
modified: '2026-11-12'
name: Jobkeepr
nav: Providers
network: true
overview: 'Jobkeepr is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Field Service Management, Contractors, Software-as-a-Service, Scheduling, and Invoicing.


  Jobkeepr''s developer surface includes pricing, engineering blog, and 10 more developer resources.'
plans:
- name: Jobkeepr Plans Pricing
  plan_count: 2
  slug: jobkeepr-com-plans-pricing
random_paper: 14
score:
  band: emerging
  composite: 18.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 18.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.27
  coverage:
    artifact_dirs: 13
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jobkeepr-com/jobkeepr-com-2026-12-08T221918.png
security:
- kind: domain-security
  name: Jobkeepr Domain Security
  slug: jobkeepr-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: jobkeepr-com
tags:
- Field Service Management
- Contractors
- Software-as-a-Service
- Scheduling
- Invoicing
website: https://jobkeepr.com/
---
