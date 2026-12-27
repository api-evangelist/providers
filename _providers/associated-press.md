---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Associated Press Agentic Access
  operation_count: 21
  slug: associated-press-agentic-access
  summary_line: 21 operations · 3 acting
api_count: 1
apis:
- description: Integrate your election systems with AP Elections API. Your election results delivery application retrieves election race information from AP Elections API to power election websites, reporting system
  name: AP Elections API
  slug: ap-elections-api
- baseURL: https://api.ap.org
  baseurl_source: declared
  description: The Account API from Associated Press — 6 operation(s) for account.
  name: Associated Press Account API
  slug: associated-press-account-api
- baseURL: https://api.ap.org
  baseurl_source: declared
  description: The Content API from Associated Press — 6 operation(s) for content.
  name: Associated Press Content API
  slug: associated-press-content-api
- baseURL: https://api.ap.org
  baseurl_source: declared
  description: The Monitors and Alerts API from Associated Press — 10 operation(s) for monitors and alerts.
  name: Associated Press Monitors and Alerts API
  slug: associated-press-monitors-and-alerts-api
artifact_total: 37
collections:
- collection_type: open
  name: Associated Press AP Media Account API
  slug: open-associated-press-account-api
- collection_type: open
  name: Associated Press AP Media Account Content API
  slug: open-associated-press-content-api
- collection_type: open
  name: Associated Press AP Media Account Monitors and Alerts API
  slug: open-associated-press-monitors-and-alerts-api
common:
- group: design
  href: https://artifacts.apis.io/associated-press/rules/associated-press-rules.yml
  title: ''
  type: Spectral
  url: rules/associated-press-rules.yml
- group: design
  href: https://artifacts.apis.io/associated-press/json-ld/associated-press-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/associated-press-context.jsonld
- group: design
  href: https://artifacts.apis.io/associated-press/vocabulary/associated-press-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/associated-press-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/associated-press/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/associated-press/data-model/associated-press-data-model.yml
  title: ''
  type: DataModel
  url: data-model/associated-press-data-model.yml
- group: auth
  href: https://artifacts.apis.io/associated-press/security/associated-press-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/associated-press-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/associated-press/errors/associated-press-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/associated-press-problem-types.yml
- group: design
  href: https://artifacts.apis.io/associated-press/conformance/associated-press-conformance.yml
  title: ''
  type: Conformance
  url: conformance/associated-press-conformance.yml
- group: agent
  href: https://artifacts.apis.io/associated-press/well-known/associated-press-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/associated-press-well-known.yml
- group: other
  href: https://artifacts.apis.io/associated-press/hosts/associated-press-hosts.yml
  title: ''
  type: Hosts
  url: hosts/associated-press-hosts.yml
- group: build
  href: https://artifacts.apis.io/associated-press/integrations/associated-press-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/associated-press-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/associated-press/vendors/associated-press-vendors.yml
  title: ''
  type: Vendors
  url: vendors/associated-press-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ap.org/terms-and-conditions/
- group: company
  title: ''
  type: Newsroom
  url: https://www.ap.org/who-we-serve/media/
- group: auth
  href: https://artifacts.apis.io/associated-press/security/associated-press-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/associated-press-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/associated-press/plans/associated-press-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/associated-press-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/associated-press/rate-limits/associated-press-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/associated-press-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/associated-press/finops/associated-press-finops.yml
  title: ''
  type: FinOps
  url: finops/associated-press-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.ap.org/insights/
- group: company
  title: ''
  type: Website
  url: https://www.ap.org/
- group: other
  href: https://artifacts.apis.io/associated-press/capabilities/associated-press-capability-edges.yml
  title: Associated Press Business Capability Map
  type: CapabilityMap
  url: capabilities/associated-press-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/associated-press/agentic-access/associated-press-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/associated-press-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/associated-press/security/associated-press-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/associated-press-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/associated-press/authentication/associated-press-authentication.yml
  title: ''
  type: Authentication
  url: authentication/associated-press-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/associatedpress
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/associated-press
- group: start
  title: Associated Press Website
  type: Portal
  url: https://www.ap.org/
- group: start
  title: AP Developer Portal
  type: Portal
  url: https://developer.ap.org/
- group: docs
  title: Developer Documentation
  type: Documentation
  url: https://developer.ap.org/
created: '2024-04-14'
description: The Associated Press (AP) is an American not-for-profit news agency founded in 1846. The AP is the world's oldest and largest newsgathering organization, serving media companies worldwide with text, photos, video, audio, and interactive content. The AP provides developer APIs for accessing election data, news content, and media assets including the AP Elections API for real-time election results, the AP Content API for news and media asset access, and the AP Media API for digital asset management integration.
features:
- description: Real-time election results delivery for federal, state, and local elections with candidate data, race calls, and vote totals.
  name: AP Elections API
- description: Access to AP's global news content including text stories, photos, video, and graphics from AP correspondents worldwide.
  name: AP Content API
- description: Digital asset management integration for AP's extensive photo and video library with metadata, rights, and distribution capabilities.
  name: AP Media API
- description: Streaming news content delivery for applications requiring real-time news updates and content ingestion.
  name: AP DataStream
finops:
- has_sources: false
  method: generated
  name: Associated Press Finops
  primary_unit: request
  service_category: API
  slug: associated-press-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/associated-press.png
integrations:
- description: AP content APIs integrate with major content management systems used by newspapers, broadcasters, and digital media publishers.
  name: Newsroom CMS Integrations
- description: Election technology vendors integrate AP Elections API for authoritative election result data in voting systems and election night reporting tools.
  name: Election Management Systems
json_schemas:
- name: accountdownloadsresponse
  property_count: 9
  slug: associated-press-accountdownloadsresponse
- name: accountfollowedtopicsresponse
  property_count: 9
  slug: associated-press-accountfollowedtopicsresponse
- name: accountplansresponse
  property_count: 9
  slug: associated-press-accountplansresponse
- name: accountquotasresponse
  property_count: 9
  slug: associated-press-accountquotasresponse
- name: accountresponse
  property_count: 9
  slug: associated-press-accountresponse
- name: contentresponse
  property_count: 9
  slug: associated-press-contentresponse
- name: feedresponse
  property_count: 10
  slug: associated-press-feedresponse
- name: monitor
  property_count: 1
  slug: associated-press-monitor
- name: monitorsResponse
  property_count: 9
  slug: associated-press-monitors-response
- name: rssresponse
  property_count: 1
  slug: associated-press-rssresponse
- name: searchresponse
  property_count: 9
  slug: associated-press-searchresponse
jsonld:
- class_count: 9
  name: Associated Press Context
  property_count: 64
  slug: associated-press-context
layout: provider
modified: '2026-10-06'
name: Associated Press
nav: Providers
network: true
overview: 'Associated Press publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Account API, Content API, Monitors and Alerts API, and 1 more. Tagged areas include Elections, Journalism, Media, News, and Content.


  The Associated Press catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Associated Press'' developer surface includes engineering blog, authentication, developer portal, documentation, and 25 more developer resources.'
plans:
- name: Associated Press Plans Pricing
  plan_count: 3
  slug: associated-press-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 5
  name: Associated Press Rate Limits
  slug: associated-press-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Associated Press API Rules
  rule_count: 55
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 5
  slug: associated-press-rules
score:
  band: developing
  composite: 42.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.82
      facet: regulatory
      mean: 15.1
      score: 27.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.23
  coverage:
    artifact_dirs: 31
    catalog_earned: 68.8
    catalog_earned_first_party: 0.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 22.0
    contract_quality: 67.0
    developer_ergonomics: 45.9
    discoverability: 67.9
    operational_transparency: 21.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 42.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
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
    score: 27.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/associated-press/associated-press-2026-06-20T172505.png
security:
- kind: authentication
  name: Associated Press Authentication
  slug: associated-press-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Associated Press Domain Security
  slug: associated-press-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Associated Press Vulnerability Disclosure
  slug: associated-press-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: associated-press-create-monitor-and-view-alerts
  slug: associated-press-create-monitor-and-view-alerts
  url: https://artifacts.apis.io/associated-press/skills/associated-press-create-monitor-and-view-alerts.md
slug: associated-press
tags:
- Elections
- Journalism
- Media
- News
- Content
use_cases:
- description: News organizations and election management companies use the AP Elections API to power live election result dashboards and reporting.
  name: Election Coverage
- description: Media companies integrate AP content APIs to supplement their own coverage with AP newswire stories and multimedia content.
  name: News Content Integration
- description: Publishers and digital media companies access AP's photo and video archive through the Media API for editorial and commercial use.
  name: Photo and Video Licensing
website: https://www.ap.org/
---
