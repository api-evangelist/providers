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
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/hostingfor-ai/plans/hostingfor-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hostingfor-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/hostingfor-ai/conformance/hostingfor-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hostingfor-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hostingfor-ai/llms/hostingfor-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hostingfor-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/hostingfor-ai/well-known/hostingfor-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hostingfor-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/hostingfor-ai/hosts/hostingfor-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hostingfor-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/hostingfor-ai/vendors/hostingfor-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hostingfor-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hostingfor.ai/terms.php
- group: start
  title: ''
  type: SignUp
  url: https://hostingfor.ai/signup.php
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hostingfor.ai/privacy.php
- group: auth
  href: https://artifacts.apis.io/hostingfor-ai/security/hostingfor-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hostingfor-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hostingfor.ai/
- group: other
  title: ''
  type: Image
  url: https://hostingfor.ai/img/logo.svg
coverage:
  checked: '2026-11-11'
  detail: Provider documentation consists of HTML pages without any published OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts.
  evidence:
  - status: 200
    url: https://hostingfor.ai/signup.php
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-11'
description: HostingFor.AI provides AI‑built website hosting, offering domain registration, SSL, static or PHP/MySQL hosting, and an MCP connector so AI assistants can publish and update sites automatically. Users can choose plans from free subdomains to custom domains, with pricing starting at $5/month. The service targets developers and AI tools seeking quick, hands‑off web deployment.
layout: provider
modified: '2026-11-11'
name: HostingFor.AI
nav: Providers
network: true
overview: 'HostingFor.AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Hosting, Artificial Intelligence, Web Hosting, Automation, and Software-as-a-Service.


  HostingFor.AI''s developer surface includes signup flow and 11 more developer resources.'
plans:
- name: HostingFor.AI Plans Pricing
  plan_count: 4
  slug: hostingfor-ai-plans-pricing
random_paper: 18
score:
  band: emerging
  composite: 18.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 18.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.35
  coverage:
    artifact_dirs: 12
    catalog_earned: 37.0
    catalog_earned_first_party: 12.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.3
  provenance:
    conformance: first-party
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
screenshot: https://apis.io/screenshots/hostingfor-ai/hostingfor-ai-2026-12-08T215059.png
security:
- kind: domain-security
  name: HostingFor.AI Domain Security
  slug: hostingfor-ai-domain-security
  summary_line: TLSv1.3
slug: hostingfor-ai
tags:
- Hosting
- Artificial Intelligence
- Web Hosting
- Automation
- Software-as-a-Service
website: https://hostingfor.ai/
---
