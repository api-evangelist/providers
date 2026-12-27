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
    agentic_access: derived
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
  score: 1.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Offprint Agentic Access
  operation_count: 4
  slug: offprint-pub-agentic-access
  summary_line: 4 operations · 3 acting
api_count: 1
apis:
- description: Bounded extraction for supported public pages and caller‑supplied HTML.
  name: Offprint Autonomous Agent API
  slug: offprint-autonomous-agent-api
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/offprint-pub/agentic-access/offprint-pub-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/offprint-pub-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/offprint-pub/rules/offprint-pub-rules.yml
  title: ''
  type: Spectral
  url: rules/offprint-pub-rules.yml
- group: design
  href: https://artifacts.apis.io/offprint-pub/conformance/offprint-pub-conformance.yml
  title: ''
  type: Conformance
  url: conformance/offprint-pub-conformance.yml
- group: agent
  href: https://artifacts.apis.io/offprint-pub/llms/offprint-pub-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/offprint-pub-llms.txt
- group: other
  href: https://artifacts.apis.io/offprint-pub/hosts/offprint-pub-hosts.yml
  title: ''
  type: Hosts
  url: hosts/offprint-pub-hosts.yml
- group: auth
  href: https://artifacts.apis.io/offprint-pub/security/offprint-pub-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/offprint-pub-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://offprint.pub/
- group: docs
  title: ''
  type: Documentation
  url: https://offprint.pub/api.md
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://offprint.pub/privacy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://offprint.pub/terms.html
- group: docs
  title: ''
  type: APIReference
  url: https://offprint.pub/api.md
created: '2026-11-19'
description: Offprint provides a web content extraction and formatting service that converts articles, essays, and longform journalism into publication‑grade PDFs, clean HTML, and multi‑modal outputs. Users can obtain token‑efficient Markdown, two‑column PDFs, and interactive 3D diagrams via a developer API, with a credit‑based pricing model and free tier for basic conversions.
image: https://offprint.pub/assets/logo-512.png
layout: provider
modified: '2026-11-19'
name: Offprint
nav: Providers
network: true
overview: 'Offprint is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Content Extraction, PDF Generation, Markdown, Artificial Intelligence, and Publishing.


  The Offprint catalog on APIs.io includes 1 Spectral governance ruleset.


  Offprint''s developer surface includes documentation, API reference, and 9 more developer resources.'
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 60
  extends:
  - spectral:oas
  name: Offprint API Rules
  rule_count: 19
  severity_counts:
    error: 17
    hint: 0
    info: 1
    warn: 1
  slug: offprint-pub-rules
score:
  band: emerging
  composite: 15.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 15.1
      score: 12.2
      weight: 0.15
    base: 16.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.73
  coverage:
    artifact_dirs: 12
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.7
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Offprint Domain Security
  slug: offprint-pub-domain-security
  summary_line: TLSv1.3
slug: offprint-pub
tags:
- Content Extraction
- PDF Generation
- Markdown
- Artificial Intelligence
- Publishing
website: https://offprint.pub/
---
