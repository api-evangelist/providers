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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 0
  name: Crouton Agentic Access
  operation_count: 45
  slug: crouton-agentic-access
  summary_line: 45 operations · 17 acting
api_count: 1
apis:
- baseURL: https://api.usecrouton.com
  baseurl_source: declared
  description: Badge catalog endpoints. Requires the `directory` resource.
  name: Crouton Badges API
  slug: crouton-badges-api
- baseURL: https://api.usecrouton.com
  baseurl_source: declared
  description: Lists are groups of profiles or teams that let users augment with custom columns and set alerts on. Requires the `directory` resource.
  name: Crouton Lists API
  slug: crouton-lists-api
- baseURL: https://api.usecrouton.com
  baseurl_source: declared
  description: Location directory endpoints. Requires the `directory` resource. JSON edits use `POST /locations/{locationId}`; pictures use `POST /locations/{locationId}/picture` (`multipart/form-data`).
  name: Crouton Locations API
  slug: crouton-locations-api
- baseURL: https://api.usecrouton.com
  baseurl_source: declared
  description: Open headcount administration endpoints. Requires the `open_headcount` resource. Team link endpoints also require `org_views`.
  name: Crouton Open Headcount API
  slug: crouton-open-headcount-api
- baseURL: https://api.usecrouton.com
  baseurl_source: declared
  description: Org view and assignment endpoints. Requires the `org_views` resource.
  name: Crouton Org Views API
  slug: crouton-org-views-api
- baseURL: https://api.usecrouton.com
  baseurl_source: declared
  description: Organization metadata endpoints. Available to any valid API key.
  name: Crouton Organization API
  slug: crouton-organization-api
- baseURL: https://api.usecrouton.com
  baseurl_source: declared
  description: People relationship view endpoints. Requires the `people_views` resource.
  name: Crouton People Views API
  slug: crouton-people-views-api
- baseURL: https://api.usecrouton.com
  baseurl_source: declared
  description: Profile directory endpoints. Requires the `directory` resource. JSON profile edits use `POST /profiles/{profileId}`; markdown description uses `GET`/`POST /profiles/{profileId}/description`; profile p
  name: Crouton Profiles API
  slug: crouton-profiles-api
- baseURL: https://api.usecrouton.com
  baseurl_source: declared
  description: Team directory endpoints. Requires the `directory` resource. JSON edits use `POST /teams/{teamId}`; pictures use `POST /teams/{teamId}/picture` (`multipart/form-data`).
  name: Crouton Teams API
  slug: crouton-teams-api
artifact_total: 20
common:
- group: agent
  href: https://artifacts.apis.io/crouton/agentic-access/crouton-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/crouton-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/crouton/rules/crouton-rules.yml
  title: ''
  type: Spectral
  url: rules/crouton-rules.yml
- group: design
  href: https://artifacts.apis.io/crouton/vocabulary/crouton-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/crouton-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/crouton/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/crouton/changelog/crouton-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/crouton-changelog.yml
- group: design
  href: https://artifacts.apis.io/crouton/conventions/crouton-conventions.yml
  title: ''
  type: Conventions
  url: conventions/crouton-conventions.yml
- group: operate
  href: https://artifacts.apis.io/crouton/lifecycle/crouton-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/crouton-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/crouton/lifecycle/crouton-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/crouton-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/crouton/errors/crouton-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/crouton-problem-types.yml
- group: design
  href: https://artifacts.apis.io/crouton/conformance/crouton-conformance.yml
  title: ''
  type: Conformance
  url: conformance/crouton-conformance.yml
- group: other
  href: https://artifacts.apis.io/crouton/overlays/crouton-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/crouton-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/crouton/llms/crouton-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/crouton-llms.txt
- group: build
  href: https://artifacts.apis.io/crouton/mcp/crouton-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/crouton-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/crouton/well-known/crouton-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/crouton-well-known.yml
- group: other
  href: https://artifacts.apis.io/crouton/hosts/crouton-hosts.yml
  title: ''
  type: Hosts
  url: hosts/crouton-hosts.yml
- group: build
  href: https://artifacts.apis.io/crouton/integrations/crouton-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/crouton-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/crouton/vendors/crouton-vendors.yml
  title: ''
  type: Vendors
  url: vendors/crouton-vendors.yml
- group: auth
  href: https://artifacts.apis.io/crouton/authentication/crouton-authentication.yml
  title: ''
  type: Authentication
  url: authentication/crouton-authentication.yml
- group: auth
  href: https://artifacts.apis.io/crouton/security/crouton-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/crouton-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://usecrouton.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://usecrouton.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://api.usecrouton.com/docs
- group: company
  title: ''
  type: Blog
  url: https://usecrouton.com/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://usecrouton.com/changelog
- group: operate
  title: ''
  type: Support
  url: https://usecrouton.com/contact
- group: start
  title: ''
  type: Login
  url: https://app.usecrouton.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/usecrouton
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.usecrouton.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://usecrouton.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://usecrouton.com/privacy
created: '2026-12-14'
description: Crouton (usecrouton.com) is a Y Combinator-backed operations platform that describes itself as the operating layer for COOs, chiefs of staff, and ops leads. It maps who is working on what, in what role, at what allocation, and how that changes over time, keeping people, teams, roles, reporting lines and assignments current across the tools a company already uses, above HRIS, project tools and spreadsheets. Crouton offers a developer API and an MCP server so internal tools and AI agents can read the same organizational data.
image: https://usecrouton.com/opengraph-image.jpg
layout: provider
modified: '2026-12-14'
name: Crouton
nav: Providers
network: true
overview: 'Crouton publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Badges API, Lists API, Locations API, and 6 more. Tagged areas include Company, Org Data, People Operations, Resource Allocation, and Workforce Planning.


  The Crouton catalog on APIs.io includes 1 Spectral governance ruleset.


  Crouton''s developer surface includes changelog, authentication, documentation, engineering blog, support, and 25 more developer resources.'
plans:
- name: Crouton Plans Pricing
  plan_count: 0
  slug: crouton-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 0
  name: Crouton Rate Limits
  slug: crouton-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Crouton API Rules
  rule_count: 62
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 3
  slug: crouton-rules
score:
  band: developing
  composite: 46.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.49
      facet: regulatory
      mean: 15.1
      score: 25.0
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 43.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.32
  coverage:
    artifact_dirs: 25
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 5.2
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 60.7
    developer_ergonomics: 39.0
    discoverability: 75.0
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 22.2
security:
- kind: authentication
  name: Crouton Authentication
  slug: crouton-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Crouton Domain Security
  slug: crouton-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: crouton-badges
  slug: crouton-badges
  url: https://artifacts.apis.io/crouton/skills/crouton-badges.md
- name: crouton-open-headcount
  slug: crouton-open-headcount
  url: https://artifacts.apis.io/crouton/skills/crouton-open-headcount.md
- name: crouton-org-lookup
  slug: crouton-org-lookup
  url: https://artifacts.apis.io/crouton/skills/crouton-org-lookup.md
- name: crouton-reporting-lines
  slug: crouton-reporting-lines
  url: https://artifacts.apis.io/crouton/skills/crouton-reporting-lines.md
- name: crouton-team-allocation
  slug: crouton-team-allocation
  url: https://artifacts.apis.io/crouton/skills/crouton-team-allocation.md
slug: crouton
tags:
- Company
- Org Data
- People Operations
- Resource Allocation
- Workforce Planning
- MCP
website: https://usecrouton.com
---
