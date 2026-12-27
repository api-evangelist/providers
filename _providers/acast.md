---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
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
    error_semantics: verified
    event_surface_described: verified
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 30.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Acast Agentic Access
  operation_count: 8
  slug: acast-agentic-access
  summary_line: 8 operations · 4 acting
api_count: 1
apis:
- description: Register HTTP callback URLs to receive real-time notifications when events occur on your account - for example when a new episode is published. Webhooks are server-to-endpoint HTTP callbacks, not a bi
  name: Acast Webhooks
  slug: acast-webhooks-api
- baseURL: https://api.acast.com
  baseurl_source: declared
  description: Place or update ad markers on an episode for dynamic ad insertion.
  name: Acast Ad Markers API
  slug: acast-ad-markers-api
- baseURL: https://api.acast.com
  baseurl_source: declared
  description: Create, read, update, and delete episodes within a show.
  name: Acast Episodes API
  slug: acast-episodes-api
- baseURL: https://api.acast.com
  baseurl_source: declared
  description: Read podcast show metadata assigned to the API key's user.
  name: Acast Shows API
  slug: acast-shows-api
artifact_total: 23
asyncapis:
- description: ''
  name: Acast Webhooks
  slug: acast-webhooks
collections:
- collection_type: open
  name: Acast Publishing Ad Markers API
  slug: open-acast-ad-markers-api
- collection_type: open
  name: Acast Publishing Ad Markers Episodes API
  slug: open-acast-episodes-api
- collection_type: open
  name: Acast Publishing Ad Markers Shows API
  slug: open-acast-shows-api
common:
- group: design
  href: https://artifacts.apis.io/acast/asyncapi/acast-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/acast-webhooks.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://learn.acast.com/en/articles/5823479-getting-started-with-headliner
- group: design
  href: https://artifacts.apis.io/acast/rules/acast-rules.yml
  title: ''
  type: Spectral
  url: rules/acast-rules.yml
- group: design
  href: https://artifacts.apis.io/acast/json-ld/acast-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/acast-context.jsonld
- group: design
  href: https://artifacts.apis.io/acast/vocabulary/acast-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/acast-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/acast/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/acast/data-model/acast-data-model.yml
  title: ''
  type: DataModel
  url: data-model/acast-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://security.acast.com
- group: design
  href: https://artifacts.apis.io/acast/errors/acast-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/acast-problem-types.yml
- group: design
  href: https://artifacts.apis.io/acast/conformance/acast-conformance.yml
  title: ''
  type: Conformance
  url: conformance/acast-conformance.yml
- group: agent
  href: https://artifacts.apis.io/acast/llms/acast-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/acast-llms.txt
- group: auth
  href: https://artifacts.apis.io/acast/well-known/acast-learn-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/acast-learn-security.txt
- group: agent
  href: https://artifacts.apis.io/acast/well-known/acast-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/acast-well-known.yml
- group: other
  href: https://artifacts.apis.io/acast/hosts/acast-hosts.yml
  title: ''
  type: Hosts
  url: hosts/acast-hosts.yml
- group: build
  href: https://artifacts.apis.io/acast/integrations/acast-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/acast-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/acast/vendors/acast-vendors.yml
  title: ''
  type: Vendors
  url: vendors/acast-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.acast.com/en/legal/terms-and-conditions-for-studio-rental-at-acast-studios-london
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.acast.com/en/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.acast.com/en/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.acast.com/en/news
- group: company
  title: ''
  type: Blog
  url: https://www.acast.com/en/blog
- group: other
  href: https://artifacts.apis.io/acast/capabilities/acast-capability-edges.yml
  title: Acast Business Capability Map
  type: CapabilityMap
  url: capabilities/acast-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/acast/agentic-access/acast-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/acast-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/acast/security/acast-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/acast-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/acast/security/acast-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/acast-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/acast/authentication/acast-authentication.yml
  title: ''
  type: Authentication
  url: authentication/acast-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/acast
- group: company
  title: ''
  type: Website
  url: https://www.acast.com
- group: docs
  title: ''
  type: Documentation
  url: https://developers.acast.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.acast.com/
- group: docs
  title: ''
  type: APIReference
  url: https://learn.acast.com/
- group: commercial
  href: https://artifacts.apis.io/acast/plans/acast-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/acast-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/acast/rate-limits/acast-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/acast-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/acast/finops/acast-finops.yml
  title: ''
  type: FinOps
  url: finops/acast-finops.yml
coverage:
  checked: '2026-12-07'
  detail: Documentation pages (e.g., https://learn.acast.com/) are HTML only and do not expose an OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract.
  evidence:
  - status: 200
    url: https://learn.acast.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-07-05'
description: Acast is a global podcast monetization platform that empowers creators to publish, distribute, and earn from their audio content. Through its suite of tools, podcasters can host shows, reach listeners on major platforms, and generate revenue via dynamic ad insertion, sponsorships, and subscription models. The company offers a public Publishing API that lets developers programmatically manage shows and episodes, place ad markers, and receive webhook notifications for events such as new episode releases. While the API documentation is openly available at developers.acast.com, access requires an API key provided by Acast’s customer success team for eligible accounts.
finops:
- has_sources: true
  method: generated
  name: Acast Finops
  primary_unit: ''
  service_category: Media and Podcasting
  slug: acast-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/acast.png
json_schemas:
- name: AdMarkers
  property_count: 1
  slug: acast-ad-markers
- name: EpisodeCreate
  property_count: 4
  slug: acast-episode-create
- name: Episode
  property_count: 7
  slug: acast-episode
- name: EpisodeUpdate
  property_count: 3
  slug: acast-episode-update
- name: Show
  property_count: 5
  slug: acast-show
jsonld:
- class_count: 5
  name: Acast Context
  property_count: 11
  slug: acast-context
layout: provider
modified: '2026-10-06'
name: Acast
nav: Providers
network: true
overview: 'Acast publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Ad Markers API, Episodes API, Shows API, and 1 more. Tagged areas include Podcasts, Podcast Hosting, Publishing, Advertising, and Monetization.


  The Acast catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Acast''s developer surface includes getting-started guide, pricing, engineering blog, authentication, documentation, API reference, and 28 more developer resources.'
plans:
- name: Acast Plans Pricing
  plan_count: 4
  slug: acast-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 3
  name: Acast Rate Limits
  slug: acast-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Acast API Rules
  rule_count: 57
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 1
  slug: acast-rules
score:
  band: developing
  composite: 50.1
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
    base: 48.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.09
  coverage:
    artifact_dirs: 32
    catalog_earned: 68.8
    catalog_earned_first_party: 0.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 22.0
    contract_quality: 68.0
    developer_ergonomics: 52.9
    discoverability: 85.7
    operational_transparency: 23.8
  previous_composite: 50.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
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
screenshot: https://apis.io/screenshots/acast/acast-2026-07-25T181426.png
security:
- kind: authentication
  name: Acast Authentication
  slug: acast-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Acast Domain Security
  slug: acast-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Acast Vulnerability Disclosure
  slug: acast-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: acast-episode-publish
  slug: acast-episode-publish
  url: https://artifacts.apis.io/acast/skills/acast-episode-publish.md
slug: acast
tags:
- Podcasts
- Podcast Hosting
- Publishing
- Advertising
- Monetization
- Media
- Audio
website: https://www.acast.com
---
