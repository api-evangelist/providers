---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 0
  name: Chaldal Agentic Access
  operation_count: 35
  slug: chaldal-agentic-access
  summary_line: 35 operations · 16 acting
api_count: 1
apis:
- baseURL: https://eggtransport.chaldal.com/api
  baseurl_source: declared
  description: The Accounts API from Chaldal — 4 operation(s) for accounts.
  name: Chaldal Accounts API
  slug: chaldal-accounts-api
- baseURL: https://eggtransport.chaldal.com/api
  baseurl_source: declared
  conformant_ops: 0
  description: The Heartbeat API from Chaldal — 2 operation(s) for heartbeat.
  name: Chaldal Heartbeat API
  slug: chaldal-heartbeat-api
- baseURL: https://eggtransport.chaldal.com/api
  baseurl_source: declared
  description: The Identity API from Chaldal — 4 operation(s) for identity.
  name: Chaldal Identity API
  slug: chaldal-identity-api
- baseURL: https://eggtransport.chaldal.com/api
  baseurl_source: declared
  description: The Organization API from Chaldal — 5 operation(s) for organization.
  name: Chaldal Organization API
  slug: chaldal-organization-api
- baseURL: https://eggtransport.chaldal.com/api
  baseurl_source: declared
  description: The Task API from Chaldal — 20 operation(s) for task.
  name: Chaldal Task API
  slug: chaldal-task-api
artifact_total: 16
collections:
- collection_type: open
  name: My Title Accounts API
  slug: open-chaldal-accounts-api
- collection_type: open
  name: My Title Accounts Heartbeat API
  slug: open-chaldal-heartbeat-api
- collection_type: open
  name: My Title Accounts Identity API
  slug: open-chaldal-identity-api
- collection_type: open
  name: My Title Accounts Organization API
  slug: open-chaldal-organization-api
- collection_type: open
  name: My Title Accounts Task API
  slug: open-chaldal-task-api
common:
- group: other
  href: https://artifacts.apis.io/chaldal/capabilities/chaldal-capability-edges.yml
  title: Chaldal Business Capability Map
  type: CapabilityMap
  url: capabilities/chaldal-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/chaldal/skills/chaldal-consolidate-consignment.md
  title: ''
  type: AgentSkill
  url: skills/chaldal-consolidate-consignment.md
- group: agent
  href: https://artifacts.apis.io/chaldal/mcp/chaldal-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/chaldal-mcp.yml
- group: other
  href: https://artifacts.apis.io/chaldal/overlays/chaldal-eggtransport-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/chaldal-eggtransport-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/chaldal/agentic-access/chaldal-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/chaldal-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/chaldal/security/chaldal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chaldal-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/chaldal/authentication/chaldal-authentication.yml
  title: ''
  type: Authentication
  url: authentication/chaldal-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://chaldal.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/chaldal
- group: company
  title: ''
  type: Blog
  url: https://chaldal.tech/
- group: operate
  title: ''
  type: Support
  url: https://chaldal.com/t/Help
- group: docs
  title: ''
  type: Documentation
  url: https://gogobangla.com/static/api-docs/
- group: docs
  title: ''
  type: APIReference
  url: https://gogobangla.com/static/api-docs/
created: '2026-07-17'
description: Chaldal is Bangladesh's largest online grocery delivery platform, founded in 2013 in Dhaka. It pioneered the "dark store" micro-warehouse model to deliver fresh food, groceries, personal care, and baby products within one hour across Dhaka, Narayanganj, Chittagong, Jashore, Khulna, Sylhet, and Rajshahi. Beyond retail grocery, Chaldal has built out supply-chain, agriculture, and logistics technology, including its Gogo Bangla / "Egg Transport" third-party-logistics arm, which exposes a public B2B delivery API. Backed by Y Combinator and 500 Global, Chaldal partners with the UN World Food Programme, UNDP, USAID, and the World Bank. Its engineering stack is F#/.NET Core, Scala, Python, and React/React Native. This profile was enriched by the API Evangelist pipeline from Chaldal's public developer surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/chaldal.png
layout: provider
modified: '2026-07-18'
name: Chaldal
nav: Providers
network: true
overview: 'Chaldal publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Accounts API, Heartbeat API, Identity API, and 2 more. Tagged areas include Company, Grocery, Delivery, Logistics, and Third Party Logistics.


  The Chaldal catalog on APIs.io includes 1 Spectral governance ruleset.


  Chaldal''s developer surface includes authentication, engineering blog, support, documentation, API reference, and 8 more developer resources.'
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: Chaldal API Rules
  rule_count: 33
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 1
  slug: chaldal-rules
score:
  band: thin
  composite: 28.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 26.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.42
  coverage:
    artifact_dirs: 23
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 46.5
    developer_ergonomics: 25.0
    discoverability: 73.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - bangladesh
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 28.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 27.8
screenshot: https://apis.io/screenshots/chaldal/chaldal-2026-07-25T205118.png
security:
- kind: authentication
  name: Chaldal Authentication
  slug: chaldal-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Chaldal Domain Security
  slug: chaldal-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Consolidate tasks into a consignment
  slug: chaldal-consolidate-consignment
  url: https://artifacts.apis.io/chaldal/skills/chaldal-consolidate-consignment.md
- name: Create and track a third-party delivery
  slug: chaldal-create-and-track-delivery
  url: https://artifacts.apis.io/chaldal/skills/chaldal-create-and-track-delivery.md
slug: chaldal
tags:
- Company
- Grocery
- Delivery
- Logistics
- Third Party Logistics
- E-Commerce
- Supply Chain
- Bangladesh
website: https://chaldal.com
---
