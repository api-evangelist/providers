---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: false
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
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
  score: 20.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: EnCirca provides domain registration and management services; API details are not publicly documented.
  name: EnCirca API
  slug: encirca-api
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/encirca-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/encirca-com/llms/encirca-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/encirca-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/encirca-com/mcp/encirca-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/encirca-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/encirca-com/well-known/encirca-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/encirca-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/encirca-com/hosts/encirca-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/encirca-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/encirca-com/vendors/encirca-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/encirca-com-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.encirca.com/trust/sunrise1
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.encirca.com/legal/terms
- group: start
  title: ''
  type: SignUp
  url: https://www.encirca.com/register.coop
- group: auth
  title: ''
  type: Security
  url: https://www.encirca.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.encirca.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.encirca.com/news
- group: other
  title: ''
  type: Leadership
  url: https://www.encirca.com/team
- group: auth
  href: https://artifacts.apis.io/encirca-com/security/encirca-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/encirca-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.encirca.com/
- group: company
  title: ''
  type: Blog
  url: https://www.encirca.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.encirca.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://www.encirca.com/support
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/EnCirca
- group: commercial
  href: https://artifacts.apis.io/encirca-com/terms/encirca-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/encirca-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/encirca-com/privacy/encirca-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/encirca-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/encirca-com/eligibility/encirca-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/encirca-com-eligibility.yml
coverage:
  checked: '2026-11-07'
  detail: Documentation pages are rendered via JavaScript and provide no machine‑readable API specification.
  evidence:
  - status: 200
    url: https://www.encirca.com/pricing
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-06'
description: EnCirca is an ICANN-accredited registrar since 2001 specializing in verified TLDs such as .bank, .cpa and .pharmacy, plus secure domain registration, website hosting, SSL and SOC 2 certified support. The company offers verified domain extensions, robust web hosting, SSL certificates, and compliance‑focused services for businesses seeking trusted online identities.
image: https://www.encirca.com/favicon.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.encirca.com.
  name: EnCirca MCP Server
  slug: encirca-com-mcp-yml
modified: '2026-11-06'
name: EnCirca
nav: Providers
network: true
overview: 'EnCirca is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Domain Registrar, Icann Accredited, Verified Tlds, Web Hosting, and SSL.


  EnCirca''s developer surface includes signup flow, engineering blog, pricing, support, and 18 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 23.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.55
      facet: regulatory
      mean: 18.4
      score: 28.7
      weight: 0.15
    base: 22.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.7
  coverage:
    artifact_dirs: 25
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 13.3
    discoverability: 70.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.7
  provenance:
    conformance: unknown
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 28.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: EnCirca Authentication
  slug: encirca-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: EnCirca Domain Security
  slug: encirca-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: encirca-com
tags:
- Domain Registrar
- Icann Accredited
- Verified Tlds
- Web Hosting
- SSL
website: https://www.encirca.com/
---
