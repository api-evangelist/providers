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
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 45.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 0
  name: EduMe Agentic Access
  operation_count: 36
  slug: edume-agentic-access
  summary_line: 36 operations · 15 acting
api_count: 1
apis:
- baseURL: https://api.edume.com
  baseurl_source: declared
  description: List available courses and guides and reassign them to learners
  name: EduMe Contents API
  slug: edume-contents-api
- baseURL: https://api.edume.com
  baseurl_source: declared
  description: List and manage available groups and teams.
  name: EduMe Groups and Teams API
  slug: edume-groups-and-teams-api
- baseURL: https://api.edume.com
  baseurl_source: declared
  description: Generate seamless links that allow your users to access content in an immediate, frictionless way.
  name: EduMe Seamless Links API
  slug: edume-seamless-links-api
- baseURL: https://api.edume.com
  baseurl_source: declared
  description: Access user, team, and course statistics to gain insights into activity, performance, and metrics.
  name: EduMe Stats API
  slug: edume-stats-api
- baseURL: https://api.edume.com
  baseurl_source: declared
  description: Check API health and availability.
  name: EduMe Status API
  slug: edume-status-api
- baseURL: https://api.edume.com
  baseurl_source: declared
  description: Demographic attributes that identify users such as employment status, location or job role.
  name: EduMe Tags API
  slug: edume-tags-api
- baseURL: https://api.edume.com
  baseurl_source: declared
  description: Manage learner profiles and associated data, including identifiers, teams, and tags.
  name: EduMe Users API
  slug: edume-users-api
artifact_total: 16
asyncapis:
- description: ''
  name: Edume Webhooks
  slug: edume-webhooks
common:
- group: other
  href: https://artifacts.apis.io/edume/capabilities/edume-capability-edges.yml
  title: EduMe Business Capability Map
  type: CapabilityMap
  url: capabilities/edume-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/edume/agentic-access/edume-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/edume-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/edume/rules/edume-rules.yml
  title: ''
  type: Spectral
  url: rules/edume-rules.yml
- group: design
  href: https://artifacts.apis.io/edume/vocabulary/edume-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/edume-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/edume/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/edume/asyncapi/edume-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/edume-webhooks.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.edume.com/security
- group: auth
  href: https://artifacts.apis.io/edume/authentication/edume-authentication.yml
  title: ''
  type: Authentication
  url: authentication/edume-authentication.yml
- group: design
  href: https://artifacts.apis.io/edume/errors/edume-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/edume-problem-types.yml
- group: design
  href: https://artifacts.apis.io/edume/conformance/edume-conformance.yml
  title: ''
  type: Conformance
  url: conformance/edume-conformance.yml
- group: agent
  href: https://artifacts.apis.io/edume/llms/edume-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/edume-llms.txt
- group: agent
  href: https://artifacts.apis.io/edume/well-known/edume-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/edume-well-known.yml
- group: other
  href: https://artifacts.apis.io/edume/hosts/edume-hosts.yml
  title: ''
  type: Hosts
  url: hosts/edume-hosts.yml
- group: other
  href: https://artifacts.apis.io/edume/vendors/edume-vendors.yml
  title: ''
  type: Vendors
  url: vendors/edume-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://help.edume.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://edume.statuspage.io/
- group: auth
  title: ''
  type: Security
  url: https://www.edume.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.edume.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.edume.com/plans
- group: company
  title: ''
  type: Newsroom
  url: https://www.edume.com/news
- group: start
  title: ''
  type: Login
  url: https://www.edume.com/sign-in
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.edume.com/whats-new
- group: company
  title: ''
  type: Blog
  url: https://www.edume.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://developers.edume.com/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://help.edume.com/getting-started/setting-up-groups
- group: docs
  title: ''
  type: Documentation
  url: https://developers.edume.com/
- group: auth
  href: https://artifacts.apis.io/edume/security/edume-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/edume-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/edume/security/edume-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/edume-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/edume/security/edume-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/edume-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.edume.com
created: '2026-11-30'
description: EduMe provides a mobile-first learning platform that enables frontline workers to access role‑specific training, checklists, and knowledge hubs directly on their devices. The solution combines AI‑generated content, integrations with HR systems like Workday and Microsoft Teams, and analytics dashboards for managers to monitor compliance and performance. It serves industries such as retail, hospitality, manufacturing, logistics, and field services, helping organizations improve safety, productivity, and employee onboarding.
image: https://www.edume.com/hubfs/Homepage%20-%20Meta%20image.png
layout: provider
modified: '2026-11-30'
name: EduMe
nav: Providers
network: true
overview: 'EduMe publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Contents API, Groups and Teams API, Seamless Links API, and 4 more. Tagged areas include Company, Learning, Mobile, Training, and Workforce.


  The EduMe catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  EduMe''s developer surface includes authentication, support, pricing, changelog, engineering blog, API reference, getting-started guide, and 23 more developer resources.'
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: EduMe API Rules
  rule_count: 45
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 3
  slug: edume-rules
score:
  band: developing
  composite: 50.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.34
      facet: regulatory
      mean: 15.1
      score: 30.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.44
  coverage:
    artifact_dirs: 21
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 22.0
    contract_quality: 55.9
    developer_ergonomics: 48.3
    discoverability: 85.7
    operational_transparency: 45.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 50.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: EduMe Authentication
  slug: edume-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: EduMe Domain Security
  slug: edume-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: EduMe Vulnerability Disclosure
  slug: edume-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: EduMe Trust Center
  slug: edume-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
skill_count: 2
skills:
- name: edume-create-and-list-teams
  slug: edume-create-and-list-teams
  url: https://artifacts.apis.io/edume/skills/edume-create-and-list-teams.md
- name: edume-create-user-with-identifier-and-team
  slug: edume-create-user-with-identifier-and-team
  url: https://artifacts.apis.io/edume/skills/edume-create-user-with-identifier-and-team.md
slug: edume
tags:
- Company
- Learning
- Mobile
- Training
- Workforce
website: https://www.edume.com
---
