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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://www.leucine.io/
- group: company
  title: ''
  type: Blog
  url: https://www.leucine.io/mes-blogs
- group: operate
  title: ''
  type: Support
  url: https://support.leucine.io/knowledge-base
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://leucine.ai/privacy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/LeucineTech
- group: agent
  href: https://artifacts.apis.io/leucine/llms/leucine-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/leucine-llms.txt
- group: other
  href: https://artifacts.apis.io/leucine/well-known/leucine-well-known.yml
  title: ''
  type: ContentSignal
  url: well-known/leucine-well-known.yml
- group: auth
  href: https://artifacts.apis.io/leucine/security/leucine-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/leucine-domain-security.yml
- group: other
  href: https://artifacts.apis.io/leucine/privacy/leucine-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/leucine-privacy-policy.yml
created: '2026-07-17'
description: Leucine is an AI-powered software platform for pharmaceutical manufacturing, quality, and laboratory operations, helping drug manufacturers plan, execute, and optimize every batch. The platform spans a Manufacturing Execution System (batch execution, batch intelligence, production logbooks, batch release, shop floor monitor, material management), a Quality Management System (AI Investigator, FDA Tracker, cleaning validation, market complaints, change control, CAPA, supplier quality, audit and deviation management), and a Laboratory Execution System (environmental monitoring, instrument logbooks, QC planning). Leucine also publishes FDA compliance research including 483 analysis and investigator profiles. As of 2026 the company is migrating its web presence from leucinetech.com and leucine.io to leucine.ai. Leucine is an enterprise SaaS vendor and does not publish a public developer API program, OpenAPI definition, SDKs, or developer portal.
image: https://cdn.prod.website-files.com/67ac6107a20267663269af6d/67d7c1c98e3ee005ed0372ac_OG%20_%20Home%20Page.png
layout: provider
modified: '2026-07-19'
name: Leucine
nav: Providers
network: true
overview: 'Leucine is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Pharmaceuticals, Manufacturing, Quality Management, and Life Sciences.


  Leucine''s developer surface includes engineering blog, support, and 7 more developer resources.'
random_paper: 21
score:
  band: minimal
  composite: 9.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.01
      facet: regulatory
      mean: 12.1
      score: 5.4
      weight: 0.15
    base: 10.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.12
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 9.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/leucine/leucine-2026-07-25T224940.png
security:
- kind: domain-security
  name: Leucine Domain Security
  slug: leucine-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: leucine
tags:
- Company
- Pharmaceuticals
- Manufacturing
- Quality Management
- Life Sciences
- Regulatory Compliance
- Artificial Intelligence
- Manufacturing Execution System
- Laboratory
website: https://www.leucine.io/
---
