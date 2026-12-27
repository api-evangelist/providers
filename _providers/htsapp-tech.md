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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: HTSApp Agentic Access
  operation_count: 3
  slug: htsapp-tech-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- baseURL: https://api.htsapp.tech
  baseurl_source: declared
  description: The meta API from HTSApp — 1 operation(s) for meta.
  name: HTSApp Meta API
  slug: htsapp-tech-meta-api
- baseURL: https://api.htsapp.tech
  baseurl_source: declared
  description: The paid API from HTSApp — 2 operation(s) for paid.
  name: HTSApp Paid API
  slug: htsapp-tech-paid-api
artifact_total: 6
common:
- group: other
  href: https://artifacts.apis.io/htsapp-tech/capabilities/htsapp-tech-capability-edges.yml
  title: HTSApp Business Capability Map
  type: CapabilityMap
  url: capabilities/htsapp-tech-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/htsapp-tech/agentic-access/htsapp-tech-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/htsapp-tech-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/htsapp-tech/rules/htsapp-tech-rules.yml
  title: ''
  type: Spectral
  url: rules/htsapp-tech-rules.yml
- group: design
  href: https://artifacts.apis.io/htsapp-tech/json-ld/htsapp-tech-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/htsapp-tech-context.jsonld
- group: design
  href: https://artifacts.apis.io/htsapp-tech/vocabulary/htsapp-tech-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/htsapp-tech-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/htsapp-tech/data-model/htsapp-tech-data-model.yml
  title: ''
  type: DataModel
  url: data-model/htsapp-tech-data-model.yml
- group: design
  href: https://artifacts.apis.io/htsapp-tech/errors/htsapp-tech-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/htsapp-tech-problem-types.yml
- group: design
  href: https://artifacts.apis.io/htsapp-tech/conformance/htsapp-tech-conformance.yml
  title: ''
  type: Conformance
  url: conformance/htsapp-tech-conformance.yml
- group: agent
  href: https://artifacts.apis.io/htsapp-tech/llms/htsapp-tech-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/htsapp-tech-llms.txt
- group: other
  href: https://artifacts.apis.io/htsapp-tech/hosts/htsapp-tech-hosts.yml
  title: ''
  type: Hosts
  url: hosts/htsapp-tech-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://htsapp.tech/privacy-numly.html
- group: company
  title: ''
  type: Newsroom
  url: https://htsapp.tech/news/
- group: docs
  title: ''
  type: APIReference
  url: https://api.htsapp.tech/docs
- group: auth
  href: https://artifacts.apis.io/htsapp-tech/security/htsapp-tech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/htsapp-tech-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://htsapp.tech/
- group: company
  title: ''
  type: Blog
  url: https://htsapp.tech/blog/
created: '2026-11-11'
description: HTSApp is a mobile app developer focused on privacy‑first, offline‑friendly experiences across Android and web platforms. Their portfolio includes puzzle games like Numly, competitive multiplayer titles such as Taplash Arena, and blockchain‑enabled arcade experiences on Avalanche. The company emphasizes small‑screen innovation, data protection, and community engagement, offering free apps that work without internet connectivity.
image: https://htsapp.tech/assets/og.jpg?v=20260729
jsonld:
- class_count: 2
  name: Htsapp Tech Context
  property_count: 6
  slug: htsapp-tech-context
layout: provider
modified: '2026-11-11'
name: HTSApp
nav: Providers
network: true
overview: 'HTSApp publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Meta API and Paid API. Tagged areas include Company, Mobile, Application, Privacy, and Gaming.


  The HTSApp catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  HTSApp''s developer surface includes API reference, engineering blog, and 14 more developer resources.'
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: HTSApp API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: htsapp-tech-rules
score:
  band: thin
  composite: 27.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.02
      facet: regulatory
      mean: 15.1
      score: 8.3
      weight: 0.15
    base: 28.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.06
  coverage:
    artifact_dirs: 20
    catalog_earned: 47.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.4
    contract_governance: 22.0
    contract_quality: 50.4
    developer_ergonomics: 9.3
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 27.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/htsapp-tech/htsapp-tech-2026-12-08T215230.png
security:
- kind: domain-security
  name: HTSApp Domain Security
  slug: htsapp-tech-domain-security
  summary_line: TLSv1.3 · HSTS
slug: htsapp-tech
tags:
- Company
- Mobile
- Application
- Privacy
- Gaming
website: https://htsapp.tech/
---
