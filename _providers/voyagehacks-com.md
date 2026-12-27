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
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: false
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: documented
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 41.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: VoyageHacks Agentic Access
  operation_count: 11
  slug: voyagehacks-com-agentic-access
  summary_line: 11 operations · 2 acting
api_count: 1
apis:
- baseURL: https://voyagehacks.com
  baseurl_source: declared
  description: The A2a API from VoyageHacks, for a2a.
  name: VoyageHacks A2a API
  slug: voyagehacks-com-a2a-api
- baseURL: https://voyagehacks.com
  baseurl_source: declared
  description: The Destinations.json API from VoyageHacks, for destinations.json.
  name: VoyageHacks Destinations.json API
  slug: voyagehacks-com-destinations-json-api
- baseURL: https://voyagehacks.com
  baseurl_source: declared
  description: The Gear.json API from VoyageHacks, for gear.json.
  name: VoyageHacks Gear.json API
  slug: voyagehacks-com-gear-json-api
- baseURL: https://voyagehacks.com
  baseurl_source: declared
  description: The Index.json API from VoyageHacks, for index.json.
  name: VoyageHacks Index.json API
  slug: voyagehacks-com-index-json-api
- baseURL: https://voyagehacks.com
  baseurl_source: declared
  description: The Index.xml API from VoyageHacks, for index.xml.
  name: VoyageHacks Index.xml API
  slug: voyagehacks-com-index-xml-api
- baseURL: https://voyagehacks.com
  baseurl_source: declared
  description: The Llms Full.txt API from VoyageHacks, for llms full.txt.
  name: VoyageHacks Llms Full.txt API
  slug: voyagehacks-com-llms-full-txt-api
- baseURL: https://voyagehacks.com
  baseurl_source: declared
  description: The Llms.txt API from VoyageHacks, for llms.txt.
  name: VoyageHacks Llms.txt API
  slug: voyagehacks-com-llms-txt-api
- baseURL: https://voyagehacks.com
  baseurl_source: declared
  description: The Mcp API from VoyageHacks, for mcp.
  name: VoyageHacks MCP API
  slug: voyagehacks-com-mcp-api
- baseURL: https://voyagehacks.com
  baseurl_source: declared
  description: The Sitemap.xml API from VoyageHacks, for sitemap.xml.
  name: VoyageHacks Sitemap.xml API
  slug: voyagehacks-com-sitemap-xml-api
- baseURL: https://voyagehacks.com
  baseurl_source: declared
  description: The VoyageHacks Read Only Content API API from VoyageHacks, for voyagehacks read only content api.
  name: VoyageHacks VoyageHacks Read Only Content API
  slug: voyagehacks-com-voyagehacks-read-only-content-api-api
artifact_total: 16
common:
- group: other
  href: https://artifacts.apis.io/voyagehacks-com/capabilities/voyagehacks-com-capability-edges.yml
  title: VoyageHacks Business Capability Map
  type: CapabilityMap
  url: capabilities/voyagehacks-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/voyagehacks-com/agentic-access/voyagehacks-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/voyagehacks-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/voyagehacks-com/rules/voyagehacks-com-rules.yml
  title: ''
  type: Spectral
  url: rules/voyagehacks-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/voyagehacks-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  title: ''
  type: Security
  url: https://voyagehacks.com/auth.md
- group: design
  href: https://artifacts.apis.io/voyagehacks-com/errors/voyagehacks-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/voyagehacks-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/voyagehacks-com/conformance/voyagehacks-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/voyagehacks-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/voyagehacks-com/llms/voyagehacks-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/voyagehacks-com-llms.txt
- group: other
  href: https://artifacts.apis.io/voyagehacks-com/a2a/voyagehacks-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/voyagehacks-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/voyagehacks-com/mcp/voyagehacks-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/voyagehacks-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/voyagehacks-com/well-known/voyagehacks-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/voyagehacks-com-security.txt
- group: agent
  href: https://artifacts.apis.io/voyagehacks-com/well-known/voyagehacks-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/voyagehacks-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/voyagehacks-com/hosts/voyagehacks-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/voyagehacks-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/voyagehacks-com/vendors/voyagehacks-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/voyagehacks-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/voyagehacks-com/security/voyagehacks-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/voyagehacks-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/voyagehacks-com/security/voyagehacks-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/voyagehacks-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://voyagehacks.com/
- group: docs
  title: ''
  type: Documentation
  url: https://voyagehacks.com/en/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://voyagehacks.com/en/privacy/
- group: commercial
  title: ''
  type: TermsOfUse
  url: https://voyagehacks.com/en/terms/
created: '2026-11-28'
description: VoyageHacks is a travel deals platform that helps travelers find the cheapest flights, hotels, car rentals, eSIMs and travel VPNs by comparing prices across hundreds of airlines and booking sites. The site publishes content in multiple languages and provides guides, weather information, and affiliate disclosures to assist users in planning affordable trips.
image: https://voyagehacks.com/images/og-default.png
layout: provider
mcp_servers:
- description: Remote MCP server at voyagehacks.com.
  name: VoyageHacks MCP Server
  slug: voyagehacks-com-mcp-yml
modified: '2026-11-28'
name: VoyageHacks
nav: Providers
network: true
overview: 'VoyageHacks publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including A2a API, Destinations.json API, Gear.json API, and 7 more. Tagged areas include Travel, Deals, Flights, Hotels, and Car Rentals.


  The VoyageHacks catalog on APIs.io includes 1 Spectral governance ruleset.


  VoyageHacks'' developer surface includes documentation and 19 more developer resources.'
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: VoyageHacks API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: voyagehacks-com-rules
score:
  band: thin
  composite: 31.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.15
  coverage:
    artifact_dirs: 16
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 47.2
    developer_ergonomics: 11.0
    discoverability: 85.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: VoyageHacks Domain Security
  slug: voyagehacks-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: VoyageHacks Vulnerability Disclosure
  slug: voyagehacks-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: get-guide
  slug: voyagehacks-com-get-guide
  url: https://artifacts.apis.io/voyagehacks-com/skills/voyagehacks-com-get-guide.md
slug: voyagehacks-com
tags:
- Travel
- Deals
- Flights
- Hotels
- Car Rentals
website: https://voyagehacks.com/
---
