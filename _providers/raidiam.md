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
  score: 3.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/raidiam/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/raidiam/changelog/raidiam-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/raidiam-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.raidiam.com/
- group: auth
  title: ''
  type: Security
  url: https://trust.raidiam.com
- group: auth
  href: https://artifacts.apis.io/raidiam/authentication/raidiam-authentication.yml
  title: ''
  type: Authentication
  url: authentication/raidiam-authentication.yml
- group: design
  href: https://artifacts.apis.io/raidiam/conformance/raidiam-conformance.yml
  title: ''
  type: Conformance
  url: conformance/raidiam-conformance.yml
- group: auth
  href: https://artifacts.apis.io/raidiam/well-known/raidiam-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/raidiam-security.txt
- group: auth
  href: https://artifacts.apis.io/raidiam/well-known/raidiam-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/raidiam-api-security.txt
- group: agent
  href: https://artifacts.apis.io/raidiam/well-known/raidiam-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/raidiam-well-known.yml
- group: other
  href: https://artifacts.apis.io/raidiam/hosts/raidiam-hosts.yml
  title: ''
  type: Hosts
  url: hosts/raidiam-hosts.yml
- group: other
  href: https://artifacts.apis.io/raidiam/vendors/raidiam-vendors.yml
  title: ''
  type: Vendors
  url: vendors/raidiam-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.raidiam.com/insights/news/raidiam-launches-trust-centre
- group: other
  title: ''
  type: Leadership
  url: https://www.raidiam.com/about/team/ralph-bragg
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/raidiam
- group: auth
  href: https://artifacts.apis.io/raidiam/security/raidiam-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/raidiam-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/raidiam/security/raidiam-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/raidiam-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/raidiam/security/raidiam-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/raidiam-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.raidiam.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.raidiam.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://www.raidiam.com/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://www.raidiam.com/developers
- group: operate
  title: ''
  type: Support
  url: https://www.raidiam.com/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.raidiam.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.raidiam.com/terms-and-conditions
coverage:
  checked: '2026-11-30'
  detail: The developer portal provides HTML documentation but no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL spec.
  evidence:
  - status: 200
    url: https://www.raidiam.com/developers
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-30'
description: Raidiam provides a trust infrastructure platform that connects, governs, and secures digital ecosystems. It enables organisations, applications, and AI agents to collaborate securely, offering solutions for agentic AI, digital identity, open finance, corporate banking connectivity, and smart data. The platform supports massive scale with billions of API calls, serving millions of consumers and thousands of organisations, and includes capabilities such as identity and access management, PKI, API gateway plugins, and MCP connector, aiming to turn trust into participation, innovation, and growth.
image: https://www.raidiam.com/images/social-share.jpg
layout: provider
modified: '2026-11-30'
name: Raidiam
nav: Providers
network: true
overview: 'Raidiam is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Trust, Infrastructure, Digital Ecosystem, and Artificial Intelligence.


  Raidiam''s developer surface includes changelog, authentication, documentation, getting-started guide, support, and 19 more developer resources.'
random_paper: 7
score:
  band: thin
  composite: 31.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.85
      facet: regulatory
      mean: 15.1
      score: 34.1
      weight: 0.15
    base: 28.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.52
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 52.8
    discoverability: 62.5
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.5
  provenance:
    conformance: first-party
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Raidiam Authentication
  slug: raidiam-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Raidiam Domain Security
  slug: raidiam-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Raidiam Vulnerability Disclosure
  slug: raidiam-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Raidiam Trust Center
  slug: raidiam-trust-center
  summary_line: SOC 2, ISO 27001, GDPR, CSA STAR
slug: raidiam
tags:
- Company
- Trust
- Infrastructure
- Digital Ecosystem
- Artificial Intelligence
- Identity
website: https://www.raidiam.com/
---
