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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Blueshoe provides a legal assistance platform with AI-driven tools; documentation is available at the MCP guide page.
  name: Blueshoe API
  slug: blueshoe-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/blueshoe/llms/blueshoe-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/blueshoe-llms.txt
- group: agent
  href: https://artifacts.apis.io/blueshoe/well-known/blueshoe-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/blueshoe-well-known.yml
- group: other
  href: https://artifacts.apis.io/blueshoe/hosts/blueshoe-hosts.yml
  title: ''
  type: Hosts
  url: hosts/blueshoe-hosts.yml
- group: other
  href: https://artifacts.apis.io/blueshoe/vendors/blueshoe-vendors.yml
  title: ''
  type: Vendors
  url: vendors/blueshoe-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.blueshoe.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.blueshoe.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.blueshoe.com/privacy
- group: start
  title: ''
  type: Login
  url: https://auth.blueshoe.com/signin
- group: docs
  title: ''
  type: Documentation
  url: https://dev.blueshoe.com/
- group: auth
  href: https://artifacts.apis.io/blueshoe/security/blueshoe-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blueshoe-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://blueshoe.com
coverage:
  checked: '2026-12-11'
  detail: The documentation is a JavaScript‑rendered page (MCP guide) with no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://www.blueshoe.com/mcp-guide
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-10'
description: Blueshoe Legal Services PLLC provides AI‑enhanced legal assistance for individuals and firms, offering free intake, automated document drafting, and attorney review without billable hours. The platform guides users through personal injury, employment, consumer finance, property, product, and environmental disputes, generating tailored demand letters and case timelines. Powered by generative AI, Blueshoe streamlines record collection, deadline tracking, and communication with insurers, while licensed Arizona attorneys supervise each step to ensure compliance and quality.
image: https://www.blueshoe.com/opengraph-image.png?opengraph-image.0-o3wjs3w9bk5.png
layout: provider
modified: '2026-12-10'
name: Blueshoe
nav: Providers
network: true
overview: 'Blueshoe is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Legal Services, Employment Law, Personal Injury, Consumer Protection, and Legal Tech.


  Blueshoe''s developer surface includes documentation and 10 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 16.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 15.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.96
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 16.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Blueshoe Domain Security
  slug: blueshoe-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: blueshoe
tags:
- Legal Services
- Employment Law
- Personal Injury
- Consumer Protection
- Legal Tech
- Law Firm Platform
website: https://blueshoe.com
---
