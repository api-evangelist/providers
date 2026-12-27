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
  band: agent-ready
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The technical shape of a world — entity records, property schemas, typed relationships, semantic predicates, tags, and lore.
  name: Orbismo API
  slug: orbismo-api
- description: 'Orbismo API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-20); not the provider''s own document.'
  name: Orbismo API
  slug: orbismo-com-api
artifact_total: 4
common:
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://orbismo.com/privacy
- group: design
  href: https://artifacts.apis.io/orbismo-com/rules/orbismo-com-rules.yml
  title: ''
  type: Spectral
  url: rules/orbismo-com-rules.yml
- group: design
  href: https://artifacts.apis.io/orbismo-com/vocabulary/orbismo-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/orbismo-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/orbismo-com/conformance/orbismo-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/orbismo-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/orbismo-com/llms/orbismo-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/orbismo-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/orbismo-com/well-known/orbismo-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/orbismo-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/orbismo-com/hosts/orbismo-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/orbismo-com-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://help.orbismo.com/
- group: docs
  title: ''
  type: APIReference
  url: https://help.orbismo.com/reference/data-model/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.orbismo.com/getting-started/what-is-orbismo/
- group: auth
  href: https://artifacts.apis.io/orbismo-com/security/orbismo-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/orbismo-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://orbismo.com/
- group: docs
  title: ''
  type: Documentation
  url: https://help.orbismo.com
- group: commercial
  title: ''
  type: Pricing
  url: https://orbismo.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://orbismo.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://orbismo.com/terms-of-service
created: '2026-11-20'
description: Orbismo provides a platform for worldbuilding and memory management, enabling AI assistants like ChatGPT and Claude to retain detailed information about people, places, events, and narratives. Users can create personal worlds, story bibles, event trackers, and more, with collaborative features for teams. The service offers free basic worlds for life and paid plans for larger teams, integrating with popular AI models to enhance storytelling, game mastering, journalism, and other creative workflows.
image: https://orbismo.com/images/og-image.png
layout: provider
modified: '2026-11-20'
name: Orbismo
nav: Providers
network: true
overview: 'Orbismo is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Worldbuilding, Creative, Collaboration, and Software-as-a-Service.


  The Orbismo catalog on APIs.io includes 1 Spectral governance ruleset.


  Orbismo''s developer surface includes support, API reference, getting-started guide, documentation, pricing, engineering blog, and 10 more developer resources.'
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 61
  extends:
  - spectral:oas
  name: Orbismo API Rules
  rule_count: 20
  severity_counts:
    error: 18
    hint: 0
    info: 1
    warn: 1
  slug: orbismo-com-rules
score:
  band: emerging
  composite: 24.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.81
      facet: regulatory
      mean: 15.1
      score: 20.5
      weight: 0.15
    base: 23.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.64
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 10.7
    developer_ergonomics: 34.9
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 24.6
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
    score: 20.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Orbismo Domain Security
  slug: orbismo-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: orbismo-com
tags:
- Artificial Intelligence
- Worldbuilding
- Creative
- Collaboration
- Software-as-a-Service
website: https://orbismo.com/
---
