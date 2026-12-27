---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/wassel-cloud/plans/wassel-cloud-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wassel-cloud-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/wassel-cloud/llms/wassel-cloud-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wassel-cloud-llms.txt
- group: other
  href: https://artifacts.apis.io/wassel-cloud/hosts/wassel-cloud-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wassel-cloud-hosts.yml
- group: other
  href: https://artifacts.apis.io/wassel-cloud/vendors/wassel-cloud-vendors.yml
  title: ''
  type: Vendors
  url: vendors/wassel-cloud-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://app.wassel.cloud/security
- group: operate
  title: ''
  type: ChangeLog
  url: https://wassel.cloud/changelog
- group: auth
  href: https://artifacts.apis.io/wassel-cloud/security/wassel-cloud-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/wassel-cloud-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/wassel-cloud/security/wassel-cloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wassel-cloud-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wassel.cloud/
- group: docs
  title: ''
  type: Documentation
  url: https://app.wassel.cloud/docs
- group: company
  title: ''
  type: Blog
  url: https://app.wassel.cloud/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://app.wassel.cloud/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.wassel.cloud/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.wassel.cloud/terms
- group: start
  title: ''
  type: SignUp
  url: https://app.wassel.cloud/signup
- group: start
  title: ''
  type: Login
  url: https://wassel.cloud/login
created: '2026-11-28'
description: Wassel provides a Managed Connectivity Platform (MCP) that enables users to connect and orchestrate a wide range of MENA region services such as logistics, payments, and messaging through a single API. The platform offers pre-built connectors to services like Bosta, Paymob, Salla, and WhatsApp, allowing rapid integration with AI assistants like Claude and ChatGPT. Users can manage credentials, set usage limits, and audit actions via a unified dashboard, simplifying complex multi‑service workflows without custom glue code.
layout: provider
modified: '2026-11-28'
name: wassel-cloud
nav: Providers
network: true
overview: 'wassel-cloud is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include MCP, Integration, MENA, Artificial Intelligence, and Automation.


  wassel-cloud''s developer surface includes changelog, documentation, engineering blog, pricing, signup flow, and 11 more developer resources.'
plans:
- name: wassel-cloud Plans Pricing
  plan_count: 3
  slug: wassel-cloud-plans-pricing
random_paper: 35
score:
  band: emerging
  composite: 23.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.78
      facet: regulatory
      mean: 15.1
      score: 20.3
      weight: 0.15
    base: 22.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.71
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 12.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 51.8
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: wassel-cloud Domain Security
  slug: wassel-cloud-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: wassel-cloud Vulnerability Disclosure
  slug: wassel-cloud-vulnerability-disclosure
  summary_line: no policy recorded
slug: wassel-cloud
tags:
- MCP
- Integration
- MENA
- Artificial Intelligence
- Automation
website: https://wassel.cloud/
---
