---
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
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.0
  scored_at: '2026-12-20'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/simbian/llms/simbian-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/simbian-llms.txt
- group: other
  href: https://artifacts.apis.io/simbian/hosts/simbian-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/simbian-hosts.yml
- group: other
  href: https://artifacts.apis.io/simbian/vendors/simbian-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/simbian-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://simbian.ai/products/pixie/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://simbian.ai/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://simbian.ai/legal/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://simbian.ai/news
- group: company
  title: ''
  type: Blog
  url: https://simbian.ai/blog
- group: auth
  href: https://artifacts.apis.io/simbian/security/simbian-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/simbian-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://simbian.ai/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://simbian.ai/
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-developer-program
  state: none
created: '2026-12-19'
description: 'Simbian protects enterprises from AI attacks. Attackers now build a new exploit for every target and cross the whole stack in one operation, so security bought as six separate products no longer holds. Simbian is one product: you set an objective, it decides which of its Agents to run, acts in the controls you already own, and scores itself against your objective. It runs in 300+ enterprise environments and publishes the Cyber Defense Benchmark.'
image: https://simbian.ai/static/images/common/seo/og/home.png
layout: provider
modified: '2026-12-19'
name: Simbian
nav: Providers
network: true
overview: 'Simbian is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include AI Security, Self‑Improving Defense, AI SOC, Threat Hunt, and Pentest.


  Simbian''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 19
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.21
      facet: regulatory
      mean: 15.1
      score: 16.5
      weight: 0.15
    base: 10.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.06
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.5
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Simbian Domain Security
  slug: simbian-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: simbian
tags:
- AI Security
- Self‑Improving Defense
- AI SOC
- Threat Hunt
- Pentest
- Detection Engineering
- NetSecOps
- MSSP
website: https://simbian.ai/
---
