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
api_count: 1
apis:
- description: Graymeta API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-03); not the provider's own document.
  name: Graymeta API
  slug: graymeta-api
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/graymeta/vendors/graymeta-vendors.yml
  title: ''
  type: Vendors
  url: vendors/graymeta-vendors.yml
- group: design
  href: https://artifacts.apis.io/graymeta/rules/graymeta-rules.yml
  title: ''
  type: Spectral
  url: rules/graymeta-rules.yml
- group: design
  href: https://artifacts.apis.io/graymeta/vocabulary/graymeta-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/graymeta-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/graymeta/conformance/graymeta-conformance.yml
  title: ''
  type: Conformance
  url: conformance/graymeta-conformance.yml
- group: agent
  href: https://artifacts.apis.io/graymeta/llms/graymeta-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/graymeta-llms.txt
- group: other
  href: https://artifacts.apis.io/graymeta/hosts/graymeta-hosts.yml
  title: ''
  type: Hosts
  url: hosts/graymeta-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://support.graymeta.com/support-tickets
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://graymeta.com/privacy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/graymeta
- group: auth
  href: https://artifacts.apis.io/graymeta/security/graymeta-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/graymeta-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://graymeta.com
coverage:
  checked: '2026-12-03'
  detail: The GrayMeta website provides no developer or API documentation and no machine‑readable contract was found.
  evidence:
  - status: 200
    url: https://graymeta.com
  reason: not-a-software-company
  state: none
created: '2026-12-02'
description: GrayMeta offers software applications for video quality control, content analysis, and version comparison, as well as a system for automated videotape digitization. Its products serve media companies, archives, studios, post‑production facilities, and other content creators that need to preserve, validate, and manage video assets throughout the media lifecycle.
image: https://graymeta.com/wp-content/uploads/2026/04/GM_MainImage-LI.jpg
layout: provider
modified: '2026-12-02'
name: Graymeta
nav: Providers
network: true
overview: 'Graymeta is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Video Quality Control, Content Analysis, Version Comparison, Videotape Digitization, and Media Preservation.


  The Graymeta catalog on APIs.io includes 1 Spectral governance ruleset.


  Graymeta''s developer surface includes support and 10 more developer resources.'
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 61
  extends:
  - spectral:oas
  name: Graymeta API Rules
  rule_count: 20
  severity_counts:
    error: 18
    hint: 0
    info: 1
    warn: 1
  slug: graymeta-rules
score:
  band: emerging
  composite: 14.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.68
      facet: regulatory
      mean: 15.1
      score: 10.6
      weight: 0.15
    base: 15.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.33
  coverage:
    artifact_dirs: 15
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
    developer_ergonomics: 4.7
    discoverability: 64.3
    operational_transparency: 4.8
  previous_composite: 14.3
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
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/graymeta/graymeta-2026-12-08T213152.png
security:
- kind: domain-security
  name: Graymeta Domain Security
  slug: graymeta-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: graymeta
tags:
- Video Quality Control
- Content Analysis
- Version Comparison
- Videotape Digitization
- Media Preservation
- Broadcast
- Post‑Production
website: https://graymeta.com
---
