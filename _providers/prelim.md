---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - security
  - sandbox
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 26.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Prelim Agentic Access
  operation_count: 11
  slug: prelim-agentic-access
  summary_line: 11 operations · 2 acting
api_count: 1
apis:
- baseURL: https://your-deployment-url.prelim.com/api/v1
  baseurl_source: declared
  description: The Application Files API from Prelim, for application files.
  name: Prelim Application Files API
  slug: prelim-application-files-api
- baseURL: https://your-deployment-url.prelim.com/api/v1
  baseurl_source: declared
  description: The Applications API from Prelim, for applications.
  name: Prelim Applications API
  slug: prelim-applications-api
- baseURL: https://your-deployment-url.prelim.com/api/v1
  baseurl_source: declared
  description: The Forms API from Prelim, for forms.
  name: Prelim Forms API
  slug: prelim-forms-api
- baseURL: https://your-deployment-url.prelim.com/api/v1
  baseurl_source: declared
  description: The Internal Users API from Prelim, for internal users.
  name: Prelim Internal Users API
  slug: prelim-internal-users-api
- baseURL: https://your-deployment-url.prelim.com/api/v1
  baseurl_source: declared
  description: The Policies API from Prelim, for policies.
  name: Prelim Policies API
  slug: prelim-policies-api
- baseURL: https://your-deployment-url.prelim.com/api/v1
  baseurl_source: declared
  description: The Roles API from Prelim, for roles.
  name: Prelim Roles API
  slug: prelim-roles-api
artifact_total: 14
common:
- group: agent
  href: https://artifacts.apis.io/prelim/agentic-access/prelim-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/prelim-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/prelim/rules/prelim-rules.yml
  title: ''
  type: Spectral
  url: rules/prelim-rules.yml
- group: agent
  href: https://artifacts.apis.io/prelim/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/prelim/changelog/prelim-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/prelim-changelog.yml
- group: design
  href: https://artifacts.apis.io/prelim/conventions/prelim-conventions.yml
  title: ''
  type: Conventions
  url: conventions/prelim-conventions.yml
- group: start
  href: https://artifacts.apis.io/prelim/sandbox/prelim-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/prelim-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.prelim.com/
- group: auth
  href: https://artifacts.apis.io/prelim/security/prelim-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/prelim-trust-center.yml
- group: design
  href: https://artifacts.apis.io/prelim/lifecycle/prelim-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/prelim-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/prelim/errors/prelim-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/prelim-problem-types.yml
- group: design
  href: https://artifacts.apis.io/prelim/conformance/prelim-conformance.yml
  title: ''
  type: Conformance
  url: conformance/prelim-conformance.yml
- group: other
  href: https://artifacts.apis.io/prelim/overlays/prelim-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/prelim-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/prelim/llms/prelim-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/prelim-llms.txt
- group: other
  href: https://artifacts.apis.io/prelim/hosts/prelim-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/prelim-hosts.yml
- group: build
  href: https://artifacts.apis.io/prelim/integrations/prelim-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/prelim-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/prelim/vendors/prelim-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/prelim-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.prelim.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.prelim.com/
- group: company
  title: ''
  type: Website
  url: https://prelim.com/
- group: auth
  href: https://artifacts.apis.io/prelim/authentication/prelim-authentication.yml
  title: ''
  type: Authentication
  url: authentication/prelim-authentication.yml
- group: auth
  href: https://artifacts.apis.io/prelim/security/prelim-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prelim-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.prelim.com/docs/what-is-prelim
- group: docs
  title: ''
  type: APIReference
  url: https://docs.prelim.com/reference/getting-started-with-your-api-1
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.prelim.com/reference/getting-started-with-your-api-1
- group: operate
  title: ''
  type: Support
  url: https://help.prelim.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://prelim.com/legal/terms-of-service
- group: company
  title: ''
  type: Blog
  url: https://prelim.com/blogs
- group: operate
  title: ''
  type: ChangeLog
  url: https://updates.prelim.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/prelim
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/prelimsolutions
- group: build
  title: ''
  type: Integrations
  url: https://prelim.com/integrations
- group: agent
  title: ''
  type: LLMsTxt
  url: https://docs.prelim.com/llms.txt
created: '2026-12-23'
description: 'Prelim (Prelim Technologies, Inc., founded 2017, Y Combinator-backed) builds a customer-experience and account-onboarding platform for banks and credit unions: consumer, business and commercial account opening online, mobile and in-branch, treasury and loan origination, a no-code UX Builder and rules engine, document generation and eSignature, and pre-built integrations with banking cores, credit bureaus and verification providers. Each institution runs its own Prelim deployment with a REST API for applications, files, forms and internal users.'
image: https://prelim.com/og-image.png
layout: provider
modified: '2026-12-23'
name: Prelim
nav: Providers
network: true
overview: 'Prelim publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Application Files API, Applications API, Forms API, and 3 more. Tagged areas include Company, Banking, Account Opening, Customer Onboarding, and Financial Services.


  The Prelim catalog on APIs.io includes 1 Spectral governance ruleset.


  Prelim''s developer surface includes changelog, sandbox, authentication, documentation, API reference, getting-started guide, support, and 25 more developer resources.'
plans:
- name: Prelim Plans Pricing
  plan_count: 0
  slug: prelim-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 0
  name: Prelim Rate Limits
  slug: prelim-rate-limits
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Prelim API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: prelim-rules
score:
  band: developing
  composite: 42.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 20.4
      score: 17.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.97
  coverage:
    artifact_dirs: 23
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 21.3
    contract_governance: 18.2
    contract_quality: 55.8
    developer_ergonomics: 55.2
    discoverability: 73.2
    operational_transparency: 33.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 17.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Prelim Authentication
  slug: prelim-authentication
  summary_line: http/apiKey · 2 schemes
- kind: domain-security
  name: Prelim Domain Security
  slug: prelim-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Prelim Trust Center
  slug: prelim-trust-center
  summary_line: SOC 2 Type II
skill_count: 1
skills:
- name: prelim-get-application-details
  slug: prelim-get-application-details
  url: https://artifacts.apis.io/prelim/skills/prelim-get-application-details.md
slug: prelim
tags:
- Company
- Banking
- Account Opening
- Customer Onboarding
- Financial Services
- Fintech
- Loan Origination
website: https://prelim.com/
---
