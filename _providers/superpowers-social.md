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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/superpowers-social/llms/superpowers-social-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/superpowers-social-llms.txt
- group: agent
  href: https://artifacts.apis.io/superpowers-social/well-known/superpowers-social-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/superpowers-social-well-known.yml
- group: other
  href: https://artifacts.apis.io/superpowers-social/hosts/superpowers-social-hosts.yml
  title: ''
  type: Hosts
  url: hosts/superpowers-social-hosts.yml
- group: other
  href: https://artifacts.apis.io/superpowers-social/vendors/superpowers-social-vendors.yml
  title: ''
  type: Vendors
  url: vendors/superpowers-social-vendors.yml
- group: auth
  href: https://artifacts.apis.io/superpowers-social/security/superpowers-social-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/superpowers-social-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://superpowers.social/
- group: docs
  title: ''
  type: APIReference
  url: https://superpowers.social/mcp
- group: operate
  title: ''
  type: Support
  url: https://superpowers.social/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://superpowers.social/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://superpowers.social/terms
coverage:
  checked: '2026-11-26'
  detail: MCP endpoint requires authentication (401) preventing contract discovery.
  evidence:
  - status: 401
    url: https://superpowers.social/mcp
  - status: 0
    url: https://api.superpowers.social/openapi.json
  reason: auth-required
  state: gated
created: '2026-11-26'
description: Superpowers Social provides a gateway that connects large language models to public content on X (Twitter) and Reddit, offering a suite of tools for searching, retrieving posts, and analyzing trends. It enables AI agents to access real‑time social media data without direct API keys, handling authentication, rate‑limits, and data aggregation. The service includes a free tier, privacy‑focused policies, and integrates with Claude, ChatGPT, and other LLM platforms. Operated by Patryk Kobielak in Poland, it aims to simplify social media data access for developers and AI applications.
image: https://superpowers.social/opengraph-image?16cd06ac04d232d5
layout: provider
modified: '2026-11-26'
name: Superpowers Social
nav: Providers
network: true
overview: 'Superpowers Social is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Social Media, Data Access, and LLM.


  Superpowers Social''s developer surface includes API reference, support, and 8 more developer resources.'
random_paper: 31
score:
  band: minimal
  composite: 9.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 10.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.48
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 8.1
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 9.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Superpowers Social Domain Security
  slug: superpowers-social-domain-security
  summary_line: TLSv1.3 · DMARC
slug: superpowers-social
tags:
- Company
- Artificial Intelligence
- Social Media
- Data Access
- LLM
website: https://superpowers.social/
---
