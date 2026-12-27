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
  score: 1.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documentation for Findable's services, as described in the provider's guides.
  name: Findable API
  slug: findable-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/thefindable-co/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/thefindable-co/llms/thefindable-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/thefindable-co-llms.txt
- group: other
  href: https://artifacts.apis.io/thefindable-co/hosts/thefindable-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/thefindable-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/thefindable-co/vendors/thefindable-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/thefindable-co-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://thefindable.co/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://thefindable.co/legal/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://thefindable.co/guides/not-showing-up-in-ai-search
- group: auth
  href: https://artifacts.apis.io/thefindable-co/security/thefindable-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thefindable-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://thefindable.co/
coverage:
  checked: '2026-11-26'
  detail: Provider's documentation pages are static HTML with no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contracts.
  evidence:
  - status: 404
    url: https://api.thefindable.co/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-25'
description: Findable provides SEO and AI search audit services, offering website audits, AI-generated content drafts, and actionable recommendations to improve search visibility and AI answer presence. The platform connects with Claude Desktop or Codex Desktop to deliver sourced audits and suggested changes for review.
image: https://thefindable.co/share-card-v1.png
layout: provider
modified: '2026-11-25'
name: Findable
nav: Providers
network: true
overview: 'Findable is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include SEO, AI Search, Website Audits, and Enterprise.


  Findable''s developer surface includes documentation and 8 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 11.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 12.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.24
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 15.6
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.2
  provenance:
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Findable Domain Security
  slug: thefindable-co-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: findable
  slug: thefindable-co-findable
  url: https://artifacts.apis.io/thefindable-co/skills/thefindable-co-findable.md
slug: thefindable-co
tags:
- SEO
- AI Search
- Website Audits
- Enterprise
website: https://thefindable.co/
---
