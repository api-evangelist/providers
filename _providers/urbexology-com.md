---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: near-conformant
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'CC-BY-4.0 architectural heritage category taxonomy (JSON) and publicly documented UNESCO/museum landmark samples (GeoJSON, GPX 1.1, KML 2.2), distributed as static files and described by a STAC 1.0.0 '
  name: Urbexology Open Heritage Datasets
  slug: open-heritage-datasets
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/urbexology-com/plans/urbexology-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/urbexology-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/urbexology-com/components/urbexology-com-components.yml
  title: ''
  type: Components
  url: components/urbexology-com-components.yml
- group: design
  href: https://artifacts.apis.io/urbexology-com/conformance/urbexology-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/urbexology-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/urbexology-com/llms/urbexology-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/urbexology-com-llms.txt
- group: other
  href: https://artifacts.apis.io/urbexology-com/a2a/urbexology-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/urbexology-com-a2a.yml
- group: other
  href: https://artifacts.apis.io/urbexology-com/hosts/urbexology-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/urbexology-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/urbexology-com/vendors/urbexology-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/urbexology-com-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://urbexology.com/
- group: docs
  title: ''
  type: Documentation
  url: https://urbexology.com/datasets/index.html
- group: company
  title: ''
  type: About
  url: https://urbexology.com/about.html
- group: operate
  title: ''
  type: FAQ
  url: https://urbexology.com/faq.html
- group: company
  title: ''
  type: Blog
  url: https://urbexology.com/blog/index.html
- group: company
  title: ''
  type: BlogRSS
  url: https://urbexology.com/feed.xml
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/FByzkdXsBj
- group: commercial
  title: ''
  type: TermsOfService
  url: https://urbexology.com/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://urbexology.com/privacy.html
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://urbexology.com/privacy.html
- group: auth
  href: https://artifacts.apis.io/urbexology-com/security/urbexology-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/urbexology-com-domain-security.yml
created: '2026-12-24'
description: Urbexology is a free, community-maintained interactive map of abandoned and potentially abandoned places worldwide (factories, hospitals, castles, military sites, mines, railways), available in 40+ languages with historical satellite timelines, plus iOS and Android apps. It publishes CC-BY-4.0 open architectural heritage datasets (taxonomy JSON and GeoJSON, GPX and KML landmark samples) described by a static STAC 1.0.0 catalog, along with an A2A agent card, llms.txt, OpenSearch, oEmbed and RSS feeds. It does not publish a REST API.
image: https://urbexology.com/imgs/embedded.jpg
layout: provider
modified: '2026-12-24'
name: Urbexology
nav: Providers
network: true
overview: 'Urbexology is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Maps, Heritage, Open Data, and GeoJSON.


  Urbexology''s developer surface includes documentation, FAQ, engineering blog, and 15 more developer resources.'
plans:
- name: Urbexology Plans Pricing
  plan_count: 1
  slug: urbexology-com-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 0
  name: Urbexology Rate Limits
  slug: urbexology-com-rate-limits
score:
  band: emerging
  composite: 20.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 13.3
      score: 19.1
      weight: 0.15
    base: 19.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.43
  coverage:
    artifact_dirs: 12
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 73.2
    operational_transparency: 0.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 19.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Urbexology Domain Security
  slug: urbexology-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: urbexology-com
tags:
- Company
- Maps
- Heritage
- Open Data
- GeoJSON
- STAC
- Urban Exploration
website: https://urbexology.com/
---
