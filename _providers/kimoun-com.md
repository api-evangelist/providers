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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/kimoun-com/llms/kimoun-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kimoun-com-llms.txt
- group: other
  href: https://artifacts.apis.io/kimoun-com/hosts/kimoun-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kimoun-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kimoun.com/legals/mentions-legales/
- group: operate
  href: https://support.kimoun.com/
  title: ''
  type: Support
  url: https://support.kimoun.com/?utm_source=kimoun&utm_medium=referral&utm_campaign=footer&utm_content=support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kimoun.com/en/legals/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/kimoun-com/security/kimoun-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kimoun-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kimoun.com/
- group: company
  title: ''
  type: Blog
  url: https://kimoun.com/blog/
coverage:
  checked: '2026-11-13'
  detail: No public API or machine‑readable contract discovered; attempts to fetch OpenAPI at https://api.kimoun.com/openapi.json failed.
  evidence:
  - status: unreachable
    url: https://api.kimoun.com/openapi.json
  reason: not-a-software-company
  state: none
created: '2026-11-13'
description: Kimoun is a Guadeloupe‑based digital agency offering web development, SEO, AI automation, and 3D printing services. It serves small businesses, artisans, and associations, providing end‑to‑end solutions from website creation to marketing automation and prototype manufacturing. The company emphasizes local presence, multilingual support, and rapid project turnaround, aiming to help clients focus on their core activities while Kimoun handles their digital needs.
image: https://kimoun.com/images/og/kimoun-og-default.png
layout: provider
modified: '2026-11-13'
name: Kimoun
nav: Providers
network: true
overview: 'Kimoun is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include SEO and Digital Services.


  Kimoun''s developer surface includes support, engineering blog, and 6 more developer resources.'
random_paper: 23
score:
  band: minimal
  composite: 9.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.31
      facet: regulatory
      mean: 15.1
      score: 13.0
      weight: 0.15
    base: 9.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.13
  coverage:
    artifact_dirs: 11
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 46.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kimoun-com/kimoun-com-2026-12-08T222800.png
security:
- kind: domain-security
  name: Kimoun Domain Security
  slug: kimoun-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: kimoun-com
tags:
- SEO
- Digital Services
website: https://kimoun.com/
---
