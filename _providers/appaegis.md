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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST (v1 + v2) and GraphQL management API for the Mammoth Cyber (Appaegis) zero-trust access platform. Administers users, teams, access roles, policies, applications, networks, registered devices, blo
  name: Mammoth Cyber Management API
  slug: mammoth-cyber-management-api
artifact_total: 5
common:
- group: company
  title: ''
  type: Website
  url: https://mammothcyber.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://github.com/appaegis/api-script-samples
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/appaegis/api-script-samples/blob/main/README.md
- group: start
  title: ''
  type: GettingStarted
  url: https://github.com/appaegis/api-script-samples#quickstart
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/appaegis/api-script-samples
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/appaegis
- group: company
  title: ''
  type: Blog
  url: https://mammothcyber.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://mammothcyber.com/contact/
- group: start
  title: ''
  type: SignUp
  url: https://mammothcyber.com/schedule-a-demo/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mammothcyber.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mammothcyber.com/policy/
- group: other
  title: ''
  type: Downloads
  url: https://mammothcyber.com/downloads/
- group: auth
  href: https://artifacts.apis.io/appaegis/authentication/appaegis-authentication.yml
  title: ''
  type: Authentication
  url: authentication/appaegis-authentication.yml
- group: design
  href: https://artifacts.apis.io/appaegis/conventions/appaegis-conventions.yml
  title: ''
  type: Conventions
  url: conventions/appaegis-conventions.yml
- group: agent
  href: https://artifacts.apis.io/appaegis/mcp/appaegis-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/appaegis-mcp.yml
- group: agent
  href: https://artifacts.apis.io/appaegis/llms/appaegis-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/appaegis-llms.txt
- group: agent
  href: https://artifacts.apis.io/appaegis/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/appaegis/packages/appaegis-packages.yml
  title: ''
  type: Packages
  url: packages/appaegis-packages.yml
- group: agent
  href: https://artifacts.apis.io/appaegis/well-known/appaegis-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/appaegis-well-known.yml
- group: auth
  href: https://artifacts.apis.io/appaegis/security/appaegis-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/appaegis-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/appaegis/terms/appaegis-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/appaegis-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/appaegis/eligibility/appaegis-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/appaegis-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/appaegis/data-license/appaegis-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/appaegis-data-license.yml
created: '2026-07-17'
description: 'Appaegis (now Mammoth Cyber) is an enterprise zero-trust access and secure enterprise browser company. Originally launched as Appaegis, the company rebranded to Mammoth Cyber and delivers an Enterprise AI Browser that unifies secure web access, data loss prevention, granular access policy, and zero-trust controls for remote workforces, BYOD, and third-party contractors. The platform is API-first: it exposes a REST management API (v1 and v2) and a GraphQL endpoint on api.mammothcyber.net for administering users, teams, access roles, policies, applications, networks, registered devices, blocked-site lists, and URL categories, with API keys issued from the management portal and a token-exchange authentication flow. This profile was seeded as a 500 Global portfolio lead and enriched from the company''s public developer surface.'
image: https://avatars.githubusercontent.com/u/53629332?v=4
layout: provider
modified: '2026-07-17'
name: Appaegis
nav: Providers
network: true
overview: 'Appaegis is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Zero Trust, Enterprise Browser, and Identity and Access Management.


  Appaegis'' developer surface includes documentation, getting-started guide, engineering blog, support, signup flow, authentication, and 17 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 25.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 25.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.15
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 50.6
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 25.2
  provenance:
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/appaegis/appaegis-2026-07-25T200708.png
security:
- kind: authentication
  name: Appaegis Authentication
  slug: appaegis-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Appaegis Domain Security
  slug: appaegis-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: Manage the Mammoth Cyber block list
  slug: appaegis-manage-block-list
  url: https://artifacts.apis.io/appaegis/skills/appaegis-manage-block-list.md
- name: Update Mammoth Cyber registered-device tags
  slug: appaegis-update-device-tags
  url: https://artifacts.apis.io/appaegis/skills/appaegis-update-device-tags.md
slug: appaegis
tags:
- Company
- Security
- Zero Trust
- Enterprise Browser
- Identity and Access Management
- Data Loss Prevention
- GenAI Security
- Identity
- SASE
website: https://mammothcyber.com
---
