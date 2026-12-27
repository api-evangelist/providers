---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 5
common:
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nostrapollo
- group: commercial
  href: https://artifacts.apis.io/provision/plans/provision-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/provision-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.useprovision.com/
- group: auth
  href: https://artifacts.apis.io/provision/security/provision-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/provision-trust-center.yml
- group: auth
  title: ''
  type: Security
  url: https://trust.provision.com
- group: design
  href: https://artifacts.apis.io/provision/lifecycle/provision-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/provision-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/provision/conformance/provision-conformance.yml
  title: ''
  type: Conformance
  url: conformance/provision-conformance.yml
- group: agent
  href: https://artifacts.apis.io/provision/llms/provision-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/provision-llms.txt
- group: auth
  href: https://artifacts.apis.io/provision/well-known/provision-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/provision-security.txt
- group: agent
  href: https://artifacts.apis.io/provision/well-known/provision-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/provision-well-known.yml
- group: other
  href: https://artifacts.apis.io/provision/hosts/provision-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/provision-hosts.yml
- group: build
  href: https://artifacts.apis.io/provision/integrations/provision-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/provision-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/provision/vendors/provision-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/provision-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.provision.com/
- group: auth
  href: https://artifacts.apis.io/provision/security/provision-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/provision-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/provision/security/provision-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/provision-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://provision.com
- group: company
  title: ''
  type: Blog
  url: https://provision.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://provision.com/pricing
- group: start
  title: ''
  type: Login
  url: https://app.provision.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://provision.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://provision.com/terms
- group: company
  title: ''
  type: Newsroom
  url: https://provision.com/news
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/provision-software-co/
- group: other
  title: ''
  type: CaseStudies
  url: https://provision.com/case-studies
- group: operate
  title: ''
  type: Contact
  url: https://provision.com/request-a-demo-general-contractors
- group: other
  title: ''
  type: Subprocessors
  url: https://trust.useprovision.com/?tab=subprocessors
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://provision.com/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://api.provision.com/api/mcp
  - status: 401
    url: https://app.provision.com/api/mcp
  - status: 200
    url: https://provision.com
  reason: partner-login
  state: gated
created: '2026-12-23'
description: Provision (Provision Software Corporation) is a Toronto-based construction technology company, founded in 2022, that builds AI agents for pre-construction teams at general contractors and subcontractors. Its Scope Agent, Chat Agent, Risk Review and RFI Agent read drawings, specifications, contracts, RFIs and addenda together and return citation-backed scope packages, answers, contract risk flags and drawing/spec conflicts. Provision is backed by Y Combinator, connects to SharePoint for document intake, and publishes a SOC 2 Type 2 trust center; it does not publish a public developer API.
image: https://provision.com/images/og/company.jpg
layout: provider
modified: '2026-12-23'
name: Provision
nav: Providers
network: true
overview: 'Provision is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Construction, Preconstruction, Artificial Intelligence, and AI Agents.


  Provision''s developer surface includes engineering blog, pricing, and 26 more developer resources.'
plans:
- name: Provision Plans Pricing
  plan_count: 3
  slug: provision-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 0
  name: Provision Rate Limits
  slug: provision-rate-limits
score:
  band: thin
  composite: 29.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.42
      facet: regulatory
      mean: 15.1
      score: 37.9
      weight: 0.15
    base: 26.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.77
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 66.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 67.9
    operational_transparency: 28.6
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Provision Domain Security
  slug: provision-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Provision Vulnerability Disclosure
  slug: provision-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Provision Trust Center
  slug: provision-trust-center
  summary_line: SOC 2 Type 2
slug: provision
tags:
- Company
- Construction
- Preconstruction
- Artificial Intelligence
- AI Agents
- Contract Review
- Document Review
- Estimating
website: https://provision.com
---
