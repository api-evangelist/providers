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
    dry_run_mode: true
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
    openapi_examples: verified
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
  score: 27.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 1
  name: Audience Agentic Access
  operation_count: 36
  slug: audience-agentic-access
  summary_line: 36 operations · 18 acting · 1 human-in-the-loop
api_count: 2
apis:
- description: API documentation for Audience platform, covering user, account, campaign and analytics endpoints.
  name: Audience API
  slug: audience-api
- baseURL: https://api.aptivada.com
  baseurl_source: declared
  description: The Account API from Audience, for account.
  name: Audience Account API
  slug: audience-account-api
- baseURL: https://api.aptivada.com
  baseurl_source: declared
  description: The Admin API from Audience, for admin.
  name: Audience Admin API
  slug: audience-admin-api
- baseURL: https://api.aptivada.com
  baseurl_source: declared
  description: The Qr API from Audience, for qr.
  name: Audience Qr API
  slug: audience-qr-api
- baseURL: https://api.aptivada.com
  baseurl_source: declared
  description: The User API from Audience, for user.
  name: Audience User API
  slug: audience-user-api
- baseURL: https://api.aptivada.com
  baseurl_source: declared
  description: The Version API from Audience, for version.
  name: Audience Version API
  slug: audience-version-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/audience/capabilities/audience-capability-edges.yml
  title: Audience Business Capability Map
  type: CapabilityMap
  url: capabilities/audience-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/audience/agentic-access/audience-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/audience-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/audience/rules/audience-rules.yml
  title: ''
  type: Spectral
  url: rules/audience-rules.yml
- group: agent
  href: https://artifacts.apis.io/audience/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/audience/authentication/audience-authentication.yml
  title: ''
  type: Authentication
  url: authentication/audience-authentication.yml
- group: design
  href: https://artifacts.apis.io/audience/errors/audience-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/audience-problem-types.yml
- group: design
  href: https://artifacts.apis.io/audience/conformance/audience-conformance.yml
  title: ''
  type: Conformance
  url: conformance/audience-conformance.yml
- group: auth
  href: https://artifacts.apis.io/audience/well-known/audience-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/audience-help-security.txt
- group: agent
  href: https://artifacts.apis.io/audience/well-known/audience-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/audience-well-known.yml
- group: other
  href: https://artifacts.apis.io/audience/hosts/audience-hosts.yml
  title: ''
  type: Hosts
  url: hosts/audience-hosts.yml
- group: other
  href: https://artifacts.apis.io/audience/vendors/audience-vendors.yml
  title: ''
  type: Vendors
  url: vendors/audience-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.audience.io/reference/getting-started-with-your-api
- group: auth
  href: https://artifacts.apis.io/audience/security/audience-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/audience-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://help.audience.io/en/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.audience.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.audience.io/privacy
- group: company
  title: ''
  type: Blog
  url: https://www.audience.io/blog
coverage:
  checked: '2026-11-30'
  detail: Developer docs are rendered as HTML shells; markdown versions are available via .md suffix but no machine‑readable OpenAPI spec is provided.
  evidence:
  - status: 200
    url: https://developer.audience.io/reference/get-user
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-29'
description: Audience provides a platform for audience engagement, enabling brands to run professional‑grade campaigns, collect leads, and activate real‑time data through predictive segments. The solution offers tools for sweepstakes, quizzes, and interactive experiences, consolidating data into unified customer profiles and integrating with advertisers. Audience’s suite includes promotions, user‑base management, scanning, case studies, templates, pricing, demos, and a help center, aiming to simplify audience monetization and drive deeper listener interaction.
layout: provider
modified: '2026-11-29'
name: Audience
nav: Providers
network: true
overview: 'Audience publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Account API, Admin API, Qr API, and 3 more. Tagged areas include Company, Audiences, Engagement, Marketing, and Software-as-a-Service.


  The Audience catalog on APIs.io includes 1 Spectral governance ruleset.


  Audience''s developer surface includes authentication, getting-started guide, documentation, pricing, engineering blog, and 12 more developer resources.'
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Audience API Rules
  rule_count: 42
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 8
  slug: audience-rules
score:
  band: thin
  composite: 36.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.83
      facet: regulatory
      mean: 15.1
      score: 20.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.39
  coverage:
    artifact_dirs: 18
    catalog_earned: 34.5
    catalog_earned_first_party: 0.0
    catalog_gap: 80.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 31.8
    contract_quality: 60.9
    developer_ergonomics: 30.8
    discoverability: 64.3
    operational_transparency: 9.5
  previous_composite: 36.4
  provenance:
    agentic_access: derived
    conformance: first-party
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
    score: 20.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/audience/audience-2026-12-08T193234.png
security:
- kind: authentication
  name: Audience Authentication
  slug: audience-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Audience Domain Security
  slug: audience-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: audience-create-and-run-campaign
  slug: audience-create-and-run-campaign
  url: https://artifacts.apis.io/audience/skills/audience-create-and-run-campaign.md
slug: audience
tags:
- Company
- Audiences
- Engagement
- Marketing
- Software-as-a-Service
---
