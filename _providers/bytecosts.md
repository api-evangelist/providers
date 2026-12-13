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
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.3
  scored_at: '2026-12-12'
api_count: 1
apis:
- description: ByteCosts aggregates pricing for AI models and GPU rentals; the site provides data downloads and guides but no public machine‑readable API contract was found.
  name: ByteCosts API
  slug: bytecosts-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/bytecosts/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/bytecosts/llms/bytecosts-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bytecosts-llms.txt
- group: other
  href: https://artifacts.apis.io/bytecosts/hosts/bytecosts-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bytecosts-hosts.yml
- group: other
  href: https://artifacts.apis.io/bytecosts/vendors/bytecosts-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bytecosts-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bytecosts.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bytecosts.com/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://bytecosts.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://bytecosts.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://bytecosts.com/blog/gstack-claude-code-setup-review/
- group: auth
  href: https://artifacts.apis.io/bytecosts/security/bytecosts-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bytecosts-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bytecosts.com
- group: docs
  title: ''
  type: Documentation
  url: https://bytecosts.com/data/
coverage:
  checked: '2026-12-05'
  detail: Documentation pages exist but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found despite probing common spec URLs.
  evidence:
  - status: 404
    url: https://api.bytecosts.com/openapi.json
  - status: 404
    url: https://bytecosts.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-05'
description: ByteCosts provides an independent, no‑login AI cost intelligence platform that aggregates pricing for over 8,600 LLM models, GPU rentals, and SaaS AI services across 327 providers. Users can estimate monthly AI workload costs, compare models, and verify source‑backed pricing data. The site offers tools, data downloads, research blog posts, and a help center, all without requiring authentication.
image: https://bytecosts.com/og/bytecosts-og.png
layout: provider
modified: '2026-12-05'
name: ByteCosts
nav: Providers
network: true
overview: 'ByteCosts is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI cost intelligence, Calculators, Pricing Index, cloud GPU pricing, and Subscription Plans.


  ByteCosts'' developer surface includes pricing, engineering blog, getting-started guide, documentation, and 8 more developer resources.'
random_paper: 12
score:
  band: emerging
  composite: 16.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 17.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.34
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 29.5
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ByteCosts Domain Security
  slug: bytecosts-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: bytecosts
tags:
- AI cost intelligence
- Calculators
- Pricing Index
- cloud GPU pricing
- Subscription Plans
website: https://bytecosts.com
---
