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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API documented at https://viralspin.ai/resources/guides/ (no machine‑readable contract found)
  name: ViralSpinAI API
  slug: viralspinai-api
- description: ViralSpinAI API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-28); not the provider's own document.
  name: ViralSpinAI API
  slug: viralspin-ai-api
artifact_total: 4
common:
- group: design
  href: https://artifacts.apis.io/viralspin-ai/rules/viralspin-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/viralspin-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/viralspin-ai/vocabulary/viralspin-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/viralspin-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/viralspin-ai/conformance/viralspin-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/viralspin-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/viralspin-ai/llms/viralspin-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/viralspin-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/viralspin-ai/hosts/viralspin-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/viralspin-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/viralspin-ai/vendors/viralspin-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/viralspin-ai-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://viralspin.ai/privacy/
- group: docs
  title: ''
  type: Documentation
  url: https://viralspin.ai/resources/guides/
- group: start
  title: ''
  type: GettingStarted
  url: https://viralspin.ai/resources/save-money-ai-email-setup/
- group: auth
  href: https://artifacts.apis.io/viralspin-ai/security/viralspin-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/viralspin-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://viralspin.ai/
coverage:
  checked: '2026-11-28'
  detail: API documentation is served as HTML pages without a machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://api.viralspin.ai/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-28'
description: ViralSpinAI is an AI‑native creative studio and workflow‑automation platform that transforms a single winning asset into dozens of platform‑ready formats. It rewrites content in your voice, generates talking‑head reels, split‑screen carousels, story videos or voice‑overs, and auto‑publishes to TikTok, Instagram, YouTube and LinkedIn. The service also offers a venture studio with products like Jarvis, Leads, AEO audit, appointment scheduler and an academy. It aims to cut creative production time by roughly 90%, enabling teams to ship content in minutes instead of days, while enforcing brand rules across major social and search engines.
image: https://www.viralspin.ai/og-image.png
layout: provider
modified: '2026-11-28'
name: ViralSpinAI
nav: Providers
network: true
overview: 'ViralSpinAI is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Creative, Automation, Marketing, and Video.


  The ViralSpinAI catalog on APIs.io includes 1 Spectral governance ruleset.


  ViralSpinAI''s developer surface includes documentation, getting-started guide, and 9 more developer resources.'
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 69
  extends:
  - spectral:oas
  name: ViralSpinAI API Rules
  rule_count: 28
  severity_counts:
    error: 26
    hint: 0
    info: 1
    warn: 1
  slug: viralspin-ai-rules
score:
  band: emerging
  composite: 17.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.63
      facet: regulatory
      mean: 15.1
      score: 10.9
      weight: 0.15
    base: 17.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.0
  coverage:
    artifact_dirs: 13
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 10.7
    developer_ergonomics: 20.9
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.0
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ViralSpinAI Domain Security
  slug: viralspin-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: viralspin-ai
tags:
- Artificial Intelligence
- Creative
- Automation
- Marketing
- Video
website: https://viralspin.ai/
---
