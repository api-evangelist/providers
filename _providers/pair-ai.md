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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/pair-ai/hosts/pair-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pair-ai-hosts.yml
- group: auth
  href: https://artifacts.apis.io/pair-ai/security/pair-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pair-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pairai.com/
- group: operate
  title: ''
  type: Support
  url: https://pairai.com/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pairai.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pairai.com/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/pairai/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://pairai.com/privacy
coverage:
  checked: '2026-12-23'
  detail: pairai.com is a Framer marketing site whose sitemap lists only home, about, support, privacy and terms; /docs, /pricing and /llms.txt return 404, api.pairai.com does not resolve, and contract discovery found no OpenAPI, GraphQL, AsyncAPI or MCP surface.
  evidence:
  - status: 200
    url: https://pairai.com/sitemap.xml
  - status: 404
    url: https://pairai.com/docs
  - status: 404
    url: https://pairai.com/pricing
  - status: 404
    url: https://pairai.com/llms.txt
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Pair AI (Reign Labs Inc., doing business as Pair AI, a Y Combinator-backed Delaware company) runs a software-engineer hiring platform built around practical, timed coding competitions instead of LeetCode-style interviews, encouraging candidates to use AI and giving employers access to a global talent community. Its About and Support pages still describe an earlier gamified, AI-assisted course platform for creators. Pair AI publishes no public API, developer documentation or machine-readable contract.
image: https://framerusercontent.com/assets/icwc9kDtvYRYfet4dEAKRN4LKw.png
layout: provider
modified: '2026-12-23'
name: Pair AI
nav: Providers
network: true
overview: 'Pair AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Hiring, Recruiting, Technical Assessment, and Coding Challenges.


  Pair AI''s developer surface includes support and 7 more developer resources.'
plans:
- name: Pair AI Plans Pricing
  plan_count: 0
  slug: pair-ai-plans-pricing
random_paper: 35
score:
  band: minimal
  composite: 8.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    base: 9.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.76
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Pair AI Domain Security
  slug: pair-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pair-ai
tags:
- Company
- Hiring
- Recruiting
- Technical Assessment
- Coding Challenges
- Artificial Intelligence
- Developers
website: https://pairai.com/
---
