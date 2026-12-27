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
  - sandbox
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
- description: 'Karat''s GraphQL API for managing technical-interview hiring workflows: query candidacies, roles, groups and users; invite candidates into assessments; and bulk-update candidacy dispositions. Hosted pe'
  name: Karat GraphQL API
  slug: karat-graphql-api
artifact_total: 6
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://karat.com/feed/
- group: company
  title: ''
  type: Website
  url: https://karat.com
- group: docs
  title: ''
  type: Documentation
  url: https://karat.slab.com/posts/karat-api-documentation-dezzam7y
- group: docs
  title: ''
  type: APIReference
  url: https://karat.slab.com/posts/karat-api-overview-6l4gprc3
- group: start
  title: ''
  type: GettingStarted
  url: https://github.com/karat/api-sdk#installation
- group: docs
  title: ''
  type: GraphQL
  url: https://github.com/karat/api-docs
- group: build
  title: ''
  type: Postman
  url: https://github.com/karat/api-docs/tree/main/Postman
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/karat
- group: company
  title: ''
  type: Blog
  url: https://karat.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://karat.com/contact-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://karat.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://karat.com/privacy/
- group: auth
  title: ''
  type: Compliance
  url: https://karat.com/customer-faq/
- group: build
  href: https://artifacts.apis.io/karat/packages/karat-packages.yml
  title: ''
  type: SDKs
  url: packages/karat-packages.yml
- group: build
  href: https://artifacts.apis.io/karat/packages/karat-packages.yml
  title: ''
  type: Packages
  url: packages/karat-packages.yml
- group: auth
  href: https://artifacts.apis.io/karat/authentication/karat-authentication.yml
  title: ''
  type: Authentication
  url: authentication/karat-authentication.yml
- group: design
  href: https://artifacts.apis.io/karat/conventions/karat-conventions.yml
  title: ''
  type: Conventions
  url: conventions/karat-conventions.yml
- group: design
  href: https://artifacts.apis.io/karat/data-model/karat-data-model.yml
  title: ''
  type: DataModel
  url: data-model/karat-data-model.yml
- group: design
  href: https://artifacts.apis.io/karat/conformance/karat-conformance.yml
  title: ''
  type: Conformance
  url: conformance/karat-conformance.yml
- group: design
  href: https://artifacts.apis.io/karat/lifecycle/karat-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/karat-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/karat/sandbox/karat-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/karat-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/karat/well-known/karat-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/karat-well-known.yml
- group: auth
  href: https://artifacts.apis.io/karat/security/karat-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/karat-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/karat/security/karat-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/karat-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/karat/mcp/karat-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/karat-mcp.yml
- group: agent
  href: https://artifacts.apis.io/karat/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/karat/llms/karat-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/karat-llms.txt
- group: other
  href: https://artifacts.apis.io/karat/privacy/karat-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/karat-privacy-policy.yml
created: '2026-07-17'
description: Karat Inc. is a Seattle-based technical interviewing platform that conducts standardized software engineering interviews for enterprise hiring teams through its community of trained Interview Engineers. Karat exposes a GraphQL API, hosted per-customer at https://{subdomain}.karat.io/api/v1/graphql, that lets talent and ATS systems programmatically manage roles and groups, look up users, invite candidates into assessments, retrieve candidacy statuses, code-challenge and interview results, and bulk-update candidacy dispositions. The API uses Bearer token authentication, Relay-style cursor pagination, and ships an example Python SDK and a Postman collection. Karat is SOC 2 Type II certified and certified under the EU-US, UK-US and Swiss-US Data Privacy Frameworks.
image: https://karat.com/wp-content/themes/karat/assets/img/png/logo.png
layout: provider
modified: '2026-10-06'
name: Karat
nav: Providers
network: true
overview: 'Karat is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Technical Interviewing, Hiring, Recruiting, and Talent Assessment.


  Karat''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, authentication, sandbox, and 21 more developer resources.'
random_paper: 11
score:
  band: thin
  composite: 28.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.58
      facet: regulatory
      mean: 15.1
      score: 25.6
      weight: 0.15
    base: 27.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.62
  coverage:
    artifact_dirs: 18
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 50.6
    discoverability: 73.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 28.6
  provenance:
    conformance: first-party
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/karat/karat-2026-07-25T223504.png
security:
- kind: authentication
  name: Karat Authentication
  slug: karat-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Karat Domain Security
  slug: karat-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Karat Trust Center
  slug: karat-trust-center
  summary_line: SOC 2 Type II, EU-US Data Privacy Framework, UK-US Data Privacy Framework, Swiss-US Data Privacy Framework
skill_count: 2
skills:
- name: Invite a candidate into a Karat assessment
  slug: karat-invite-candidate
  url: https://artifacts.apis.io/karat/skills/karat-invite-candidate.md
- name: Sync and disposition candidacy statuses
  slug: karat-sync-candidacy-statuses
  url: https://artifacts.apis.io/karat/skills/karat-sync-candidacy-statuses.md
slug: karat
tags:
- Company
- Technical Interviewing
- Hiring
- Recruiting
- Talent Assessment
- Engineering
- GraphQL
website: https://karat.com
---
