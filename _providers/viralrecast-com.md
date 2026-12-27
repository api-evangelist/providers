---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    operation_distinctiveness: false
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
  score: 30.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://viralrecast.com
  baseurl_source: declared
  description: ViralRecast API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-28); not the provider's own document.
  name: ViralRecast API
  slug: viralrecast-com-api
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/viralrecast-com/plans/viralrecast-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/viralrecast-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/viralrecast-com/rules/viralrecast-com-rules.yml
  title: ''
  type: Spectral
  url: rules/viralrecast-com-rules.yml
- group: design
  href: https://artifacts.apis.io/viralrecast-com/json-ld/viralrecast-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/viralrecast-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/viralrecast-com/vocabulary/viralrecast-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/viralrecast-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/viralrecast-com/data-model/viralrecast-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/viralrecast-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/viralrecast-com/conformance/viralrecast-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/viralrecast-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/viralrecast-com/llms/viralrecast-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/viralrecast-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/viralrecast-com/well-known/viralrecast-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/viralrecast-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/viralrecast-com/hosts/viralrecast-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/viralrecast-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://viralrecast.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://viralrecast.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://viralrecast.com/pricing
- group: start
  title: ''
  type: Login
  url: https://viralrecast.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://viralrecast.com/docs
- group: auth
  href: https://artifacts.apis.io/viralrecast-com/security/viralrecast-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/viralrecast-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://viralrecast.com/
coverage:
  checked: '2026-11-28'
  detail: Provider documentation is HTML only and no machine‑readable OpenAPI/AsyncAPI/GraphQL spec was found.
  evidence:
  - status: 200
    url: https://viralrecast.com/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: ViralRecast provides AI‑assisted content research and weekly editorial plans for marketing teams. It scans public social media posts, ranks them with a proprietary Viral Score and delivers ready‑to‑use briefs, transcriptions and adaptation suggestions. Plans range from a free tier with 150 credits to paid subscriptions for agencies, offering API access for developers to integrate the service.
image: https://viralrecast.com/og-image.png
json_schemas:
- name: GetFilesJobAssinaturaClip1Mp4Response
  property_count: 1
  slug: viralrecast-com-get-files-job-assinatura-clip1-mp4-response
- name: PostMcpRequest
  property_count: 4
  slug: viralrecast-com-post-mcp-request
- name: PostMcpResponse
  property_count: 6
  slug: viralrecast-com-post-mcp-response
jsonld:
- class_count: 3
  name: Viralrecast Com Context
  property_count: 9
  slug: viralrecast-com-context
layout: provider
modified: '2026-11-28'
name: ViralRecast
nav: Providers
network: true
overview: 'ViralRecast is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Marketing, Content, Social Media, and Automation.


  The ViralRecast catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ViralRecast''s developer surface includes pricing, documentation, and 14 more developer resources.'
plans:
- name: ViralRecast Plans Pricing
  plan_count: 6
  slug: viralrecast-com-plans-pricing
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: ViralRecast API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: viralrecast-com-rules
score:
  band: thin
  composite: 30.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    base: 30.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.75
  coverage:
    artifact_dirs: 17
    catalog_earned: 68.8
    catalog_earned_first_party: 12.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 23.7
    developer_ergonomics: 9.3
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.7
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ViralRecast Domain Security
  slug: viralrecast-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: viralrecast-com
tags:
- Artificial Intelligence
- Marketing
- Content
- Social Media
- Automation
website: https://viralrecast.com/
---
