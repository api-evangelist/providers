---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
  - '{''url'': ''https://www.paga.com/'', ''status'': 302, ''note'': ''declared website redirects to https://www.mypaga.com/pagagroup/ — a different registrable domain (paga.com -> mypaga.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    error_semantics: documented
    event_surface_described: verified
    idempotency: documented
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
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.1
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 17
  human_in_the_loop: 1
  name: Paga Agentic Access
  operation_count: 23
  slug: paga-agentic-access
  summary_line: 23 operations · 17 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: OAuth-based hosted checkout that lets third parties charge a customer's Paga wallet and read account/merchant details after the customer authorizes access. Documented separately from the hash-authenti
  name: Paga Connect
  slug: paga-connect-api
- baseURL: https://collect.paga.com
  baseurl_source: declared
  description: Disbursements, airtime/data, merchant payments, deposits, onboarding.
  name: Paga Business API
  slug: paga-business-api
- baseURL: https://collect.paga.com
  baseurl_source: declared
  description: NGN collections - payment requests and persistent payment accounts.
  name: Paga Collect API
  slug: paga-collect-api
- baseURL: https://collect.paga.com
  baseurl_source: declared
  description: Bank-account mandate tokenization and recurring debits.
  name: Paga Direct Debit API
  slug: paga-direct-debit-api
- baseURL: https://collect.paga.com
  baseurl_source: declared
  description: Look-up operations - banks, mobile operators, status.
  name: Paga Reference API
  slug: paga-reference-api
artifact_total: 27
asyncapis:
- description: ''
  name: Paga Webhooks
  slug: paga-webhooks
collections:
- collection_type: postman
  name: Paga Developer Business API
  slug: postman-paga-business-api
- collection_type: postman
  name: Paga Developer Business Collect API
  slug: postman-paga-collect-api
- collection_type: postman
  name: Paga Developer Business Direct Debit API
  slug: postman-paga-direct-debit-api
- collection_type: postman
  name: Paga Developer Business Reference API
  slug: postman-paga-reference-api
- collection_type: open
  name: Paga Developer Business API
  slug: open-paga-business-api
- collection_type: open
  name: Paga Developer Business Collect API
  slug: open-paga-collect-api
- collection_type: open
  name: Paga Developer Business Direct Debit API
  slug: open-paga-direct-debit-api
- collection_type: open
  name: Paga Developer Business Reference API
  slug: open-paga-reference-api
common:
- group: other
  href: https://artifacts.apis.io/paga/capabilities/paga-capability-edges.yml
  title: Paga Business Capability Map
  type: CapabilityMap
  url: capabilities/paga-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/paga/overview
- group: agent
  href: https://artifacts.apis.io/paga/agentic-access/paga-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/paga-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/paga/security/paga-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/paga-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/paga/security/paga-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/paga-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/paga/security/paga-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/paga-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/paga/authentication/paga-authentication.yml
  title: ''
  type: Authentication
  url: authentication/paga-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Paga-Developer-Community
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/paga-tech
- group: company
  title: ''
  type: Website
  url: https://www.paga.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer-docs.paga.com/
- group: commercial
  href: https://artifacts.apis.io/paga/plans/paga-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/paga-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/paga/rate-limits/paga-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/paga-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/paga/finops/paga-finops.yml
  title: ''
  type: FinOps
  url: finops/paga-finops.yml
- group: build
  href: https://artifacts.apis.io/paga/packages/paga-packages.yml
  title: ''
  type: Packages
  url: packages/paga-packages.yml
- group: build
  href: https://artifacts.apis.io/paga/packages/paga-packages.yml
  title: ''
  type: SDKs
  url: packages/paga-packages.yml
- group: agent
  href: https://artifacts.apis.io/paga/mcp/paga-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/paga-mcp.yml
- group: agent
  href: https://artifacts.apis.io/paga/llms/paga-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/paga-llms.txt
- group: other
  href: https://artifacts.apis.io/paga/overlays/paga-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/paga-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/paga/conformance/paga-conformance.yml
  title: ''
  type: Conformance
  url: conformance/paga-conformance.yml
- group: auth
  href: https://artifacts.apis.io/paga/security/paga-trust-center.yml
  title: ''
  type: Compliance
  url: security/paga-trust-center.yml
- group: design
  href: https://artifacts.apis.io/paga/errors/paga-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/paga-error-codes.yml
- group: design
  href: https://artifacts.apis.io/paga/lifecycle/paga-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/paga-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.paga.com
- group: start
  href: https://artifacts.apis.io/paga/sandbox/paga-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/paga-sandbox.yml
- group: design
  href: https://artifacts.apis.io/paga/conventions/paga-conventions.yml
  title: ''
  type: Conventions
  url: conventions/paga-conventions.yml
- group: design
  href: https://artifacts.apis.io/paga/conventions/paga-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/paga-conventions.yml
- group: design
  href: https://artifacts.apis.io/paga/components/paga-components.yml
  title: ''
  type: Components
  url: components/paga-components.yml
- group: design
  href: https://artifacts.apis.io/paga/data-model/paga-data-model.yml
  title: ''
  type: DataModel
  url: data-model/paga-data-model.yml
- group: design
  href: https://artifacts.apis.io/paga/asyncapi/paga-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/paga-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/paga/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer-docs.paga.com/
- group: start
  title: ''
  type: Quickstart
  url: https://developer-docs.paga.com/docs/create-an-account
- group: operate
  title: ''
  type: Support
  url: https://www.paga.com/contact
- group: company
  title: ''
  type: Blog
  url: https://paga.blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.paga.com/terms
- group: commercial
  href: https://artifacts.apis.io/paga/terms/paga-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/paga-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/paga/eligibility/paga-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/paga-eligibility.yml
created: '2026-07-17'
description: Paga (Pagatech Financial Services Limited) is a Nigerian mobile-money and payments company founded in 2009 and licensed by the Central Bank of Nigeria. Its developer platform exposes REST APIs - the Business API, Collect API, and Direct Debit API - for disbursements, airtime/data and bill payments, bank deposits, and NGN collections via payment requests and persistent (NUBAN) account numbers. Authentication combines a principal/credential key pair with a per-request SHA-512 hash header.
finops:
- has_sources: true
  method: generated
  name: Paga Finops
  primary_unit: ''
  service_category: Payments and Financial Services
  slug: paga-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/paga.png
layout: provider
modified: '2026-07-17'
name: Paga
nav: Providers
network: true
overview: 'Paga publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Business API, Collect API, Direct Debit API, and 2 more. Tagged areas include Payments, Mobile Money, Fintech, Collection, and Nigeria.


  The Paga catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Paga''s developer surface includes authentication, documentation, sandbox, quickstart, support, engineering blog, and 32 more developer resources.'
plans:
- name: Paga Plans Pricing
  plan_count: 2
  slug: paga-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 2
  name: Paga Rate Limits
  slug: paga-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Paga API Rules
  rule_count: 55
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 1
  slug: paga-rules
score:
  band: developing
  composite: 51.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.61
      facet: regulatory
      mean: 19.5
      score: 36.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.32
  coverage:
    artifact_dirs: 37
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.2
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 54.9
    developer_ergonomics: 72.7
    discoverability: 73.2
    operational_transparency: 40.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - nigeria
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  previous_composite: 51.1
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
    regime: Payments
    regime_id: payments
    score: 36.9
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/paga/paga-2026-08-07T191255.png
security:
- kind: authentication
  name: Paga Authentication
  slug: paga-authentication
  summary_line: http/apiKey · 4 schemes
- kind: domain-security
  name: Paga Domain Security
  slug: paga-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Paga Vulnerability Disclosure
  slug: paga-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Paga Trust Center
  slug: paga-trust-center
  summary_line: PCI DSS, CBN licensed (Mobile Money Operator), NDPR (Nigeria Data Protection Regulation)
skill_count: 4
skills:
- name: Collect a payment with Paga
  slug: paga-collect-payment
- name: Set up and charge a direct-debit mandate
  slug: paga-direct-debit
- name: Disburse funds with the Paga Business API
  slug: paga-disburse-funds
- name: Issue a persistent payment account
  slug: paga-persistent-account
slug: paga
tags:
- Payments
- Mobile Money
- Fintech
- Collection
- Nigeria
website: https://www.paga.com/
---
