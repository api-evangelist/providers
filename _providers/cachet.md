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
    openapi_examples: verified
    operation_distinctiveness: na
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
  score: 22.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Cachet Agentic Access
  operation_count: 4
  slug: cachet-agentic-access
  summary_line: 4 operations · 4 acting
api_count: 3
apis:
- baseURL: https://partners.cachet.me
  baseurl_source: contract
  description: Endpoint where to send the connect request
  name: Cachet Connect API
  slug: cachet-connect-api
- baseURL: https://platform-api.cachet.me
  baseurl_source: declared
  description: Event actions which are sent by the platform to Cachet involving gig-workers tasks done on the platform
  name: Cachet Gig-Events API
  slug: cachet-gig-events-api
- baseURL: https://platform-api.cachet.me
  baseurl_source: declared
  description: User actions to send user-related data from platform to Cachet
  name: Cachet User API
  slug: cachet-user-api
- baseURL: https://platform-api.cachet.me
  baseurl_source: declared
  description: Used to notify Cachet about vehicle events
  name: Cachet Vehicle events API
  slug: cachet-vehicle-events-api
arazzos:
- description: Register a gig-worker on the Cachet Platform (Verify) API, then report a completed task event for that worker. Requires x-api-key and x-api-username headers issued by the Cachet IT team.
  name: Cachet gig-worker onboarding and task reporting
  slug: cachet-gig-onboarding
artifact_total: 16
collections:
- collection_type: open
  name: Cachet Parking Connect API
  slug: open-cachet-connect-api
- collection_type: open
  name: Cachet Parking Connect Gig-Events API
  slug: open-cachet-gig-events-api
- collection_type: open
  name: Cachet Parking Connect User API
  slug: open-cachet-user-api
- collection_type: open
  name: Cachet Parking Connect Vehicle events API
  slug: open-cachet-vehicle-events-api
common:
- group: other
  href: https://artifacts.apis.io/cachet/overlays/cachet-parking-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cachet-parking-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://cachet.me/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.cachet.me/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.cachet.me/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.cachet.me/
- group: operate
  title: ''
  type: Support
  url: https://help.cachet.me/en/
- group: company
  title: ''
  type: Blog
  url: https://cachet.me/en/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://cachet.me/en/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.cachet.me/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cachet.me/en/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cachet.me/en/privacy-policy
- group: auth
  href: https://artifacts.apis.io/cachet/authentication/cachet-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cachet-authentication.yml
- group: agent
  href: https://artifacts.apis.io/cachet/mcp/cachet-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/cachet-mcp.yml
- group: agent
  href: https://artifacts.apis.io/cachet/llms/cachet-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cachet-llms.txt
- group: design
  href: https://artifacts.apis.io/cachet/conventions/cachet-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cachet-conventions.yml
- group: design
  href: https://artifacts.apis.io/cachet/conformance/cachet-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cachet-conformance.yml
- group: design
  href: https://artifacts.apis.io/cachet/errors/cachet-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cachet-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cachet/lifecycle/cachet-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cachet-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/cachet/sandbox/cachet-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/cachet-sandbox.yml
- group: design
  href: https://artifacts.apis.io/cachet/data-model/cachet-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cachet-data-model.yml
- group: agent
  href: https://artifacts.apis.io/cachet/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cachet/arazzo/cachet-gig-onboarding.yml
  title: Cachet gig-worker onboarding and task reporting
  type: Arazzo
  url: arazzo/cachet-gig-onboarding.yml
- group: auth
  href: https://artifacts.apis.io/cachet/security/cachet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cachet-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/cachet/agentic-access/cachet-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cachet-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/cachet/terms/cachet-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cachet-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cachet/privacy/cachet-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cachet-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cachet/eligibility/cachet-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cachet-eligibility.yml
created: '2026-07-17'
description: 'Cachet OÜ is an Estonian InsurTech that provides adaptive, usage-based insurance for digital platforms and their users across new mobility, gig work, and car-sharing. Digital platforms integrate Cachet through three inbound event APIs: the Parking API (car-sharing fleets stream vehicle events so Cachet manages parking), the Verify / Platform API (gig-work platforms register workers and push task events to drive worker protection), and the Partners API (embed a prefilled Cachet onboarding link into a partner app). All three are OpenAPI 3.1 and authenticated with issued x-api-key and x-api-username headers. Cachet is backed by Techstars; notable platform clients include Bolt, Bird, Ryde, and TaskRabbit.'
image: https://cachet.me/assets/img/social_share.jpg
layout: provider
modified: '2026-07-18'
name: Cachet
nav: Providers
network: true
overview: 'Cachet publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Connect API, Gig-Events API, User API, and 1 more. Tagged areas include Company, Insurance, Insurtech, Mobility, and Gig Economy.


  The Cachet catalog on APIs.io includes 1 Spectral governance ruleset.


  Cachet''s developer surface includes documentation, API reference, support, engineering blog, pricing, signup flow, authentication, and 20 more developer resources.'
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Cachet API Rules
  rule_count: 61
  severity_counts:
    error: 58
    hint: 0
    info: 2
    warn: 1
  slug: cachet-rules
score:
  band: developing
  composite: 42.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.33
      facet: regulatory
      mean: 16.6
      score: 18.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.66
  coverage:
    artifact_dirs: 29
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 18.2
    contract_quality: 60.7
    developer_ergonomics: 52.9
    discoverability: 78.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - estonia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 18.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/cachet/cachet-2026-07-25T204205.png
security:
- kind: authentication
  name: Cachet Authentication
  slug: cachet-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Cachet Domain Security
  slug: cachet-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: Onboard a gig worker and record a task event
  slug: cachet-onboard-gig-worker
  url: https://artifacts.apis.io/cachet/skills/cachet-onboard-gig-worker.md
- name: Generate a prefilled Cachet onboarding link
  slug: cachet-partner-connect
  url: https://artifacts.apis.io/cachet/skills/cachet-partner-connect.md
- name: Report a car-sharing vehicle event for parking
  slug: cachet-report-parking-event
  url: https://artifacts.apis.io/cachet/skills/cachet-report-parking-event.md
slug: cachet
tags:
- Company
- Insurance
- Insurtech
- Mobility
- Gig Economy
- Car Sharing
- Embedded Insurance
- Event
website: https://cachet.me/
---
