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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Remi Agentic Access
  operation_count: 15
  slug: remi-agentic-access
  summary_line: 15 operations · 4 acting
api_count: 1
apis:
- baseURL: https://api.remihq.com
  baseurl_source: declared
  description: A bid request is a Remi job. It is composed of a homeowner and an address. It is the starting point for a job.
  name: Remi Bid Request API
  slug: remi-bid-request-api
- baseURL: https://api.remihq.com
  baseurl_source: declared
  description: The Claim API from Remi, for claim.
  name: Remi Claim API
  slug: remi-claim-api
- baseURL: https://api.remihq.com
  baseurl_source: declared
  description: System endpoints
  name: Remi Health API
  slug: remi-health-api
- baseURL: https://api.remihq.com
  baseurl_source: declared
  description: The homeowner contract, also referred to as an HIC (Home Improvement Contract). This is the document that the homeowner signs to authorize the work.
  name: Remi HIC API
  slug: remi-hic-api
- baseURL: https://api.remihq.com
  baseurl_source: declared
  description: Notice to proceed is construction jargon for "permission". Once NTP is submitted to Remi, the job will be scheduled and work will begin
  name: Remi NTP API
  slug: remi-ntp-api
- baseURL: https://api.remihq.com
  baseurl_source: declared
  description: Projects are children of bid requests. They are generated based on the scope of work contained in the approved quote.
  name: Remi Project API
  slug: remi-project-api
- baseURL: https://api.remihq.com
  baseurl_source: declared
  description: 'Quotes are estimates for the cost of a roof. Each bid request can have multiple quotes. However, only 1 will be active. The active quote will be used to send documents, and will become the scope of a '
  name: Remi Quote API
  slug: remi-quote-api
artifact_total: 24
common:
- group: agent
  href: https://artifacts.apis.io/remi/agentic-access/remi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/remi-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/remi/rules/remi-rules.yml
  title: ''
  type: Spectral
  url: rules/remi-rules.yml
- group: design
  href: https://artifacts.apis.io/remi/json-ld/remi-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/remi-context.jsonld
- group: design
  href: https://artifacts.apis.io/remi/vocabulary/remi-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/remi-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/remi/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/remi/data-model/remi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/remi-data-model.yml
- group: design
  href: https://artifacts.apis.io/remi/conventions/remi-conventions.yml
  title: ''
  type: Conventions
  url: conventions/remi-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.remihq.com/
- group: auth
  href: https://artifacts.apis.io/remi/security/remi-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/remi-trust-center.yml
- group: design
  href: https://artifacts.apis.io/remi/lifecycle/remi-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/remi-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/remi/errors/remi-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/remi-problem-types.yml
- group: design
  href: https://artifacts.apis.io/remi/conformance/remi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/remi-conformance.yml
- group: agent
  href: https://artifacts.apis.io/remi/well-known/remi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/remi-well-known.yml
- group: other
  href: https://artifacts.apis.io/remi/hosts/remi-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/remi-hosts.yml
- group: build
  href: https://artifacts.apis.io/remi/integrations/remi-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/remi-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/remi/vendors/remi-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/remi-vendors.yml
- group: auth
  href: https://artifacts.apis.io/remi/authentication/remi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/remi-authentication.yml
- group: auth
  href: https://artifacts.apis.io/remi/security/remi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/remi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.remihq.com
- group: operate
  title: ''
  type: StatusPage
  url: https://status.remihq.com/
- group: company
  title: ''
  type: Blog
  url: https://www.remihq.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.remihq.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.remihq.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/remihq
- group: operate
  title: ''
  type: Support
  url: https://www.remihq.com/faq
- group: company
  title: ''
  type: About
  url: https://www.remihq.com/about
- group: company
  title: ''
  type: Careers
  url: https://www.remihq.com/careers
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://www.remihq.com/privacy-policy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.remihq.com/privacy-policy
created: '2026-12-23'
description: Remi (Remi Labs, Inc., Lehi, Utah) is a Y Combinator-backed residential roofing company that pairs homeowners with licensed, insured partner crews at a guaranteed price, covering roof replacement, roof work with solar removal and reinstall, and insurance roof claims. It publishes the Remi Public API, an API-key authenticated partner API that lets external partners such as solar installers create bid requests, retrieve and approve roof quotes, send homeowner contracts, submit notices to proceed and pull project completion-of-work files.
image: https://www.remihq.com/opengraph-image-1j7jya?94ffaa6c0c368c46
json_schemas:
- name: BillingAddress
  property_count: 5
  slug: remi-billing-address
- name: Homeowner
  property_count: 7
  slug: remi-homeowner
- name: Phase
  property_count: 2
  slug: remi-phase
- name: Project
  property_count: 13
  slug: remi-project
- name: PropertyAddress
  property_count: 7
  slug: remi-property-address
- name: Quote
  property_count: 10
  slug: remi-quote
jsonld:
- class_count: 8
  name: Remi Context
  property_count: 39
  slug: remi-context
layout: provider
modified: '2026-12-23'
name: Remi
nav: Providers
network: true
overview: 'Remi publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Bid Request API, Claim API, Health API, and 4 more. Tagged areas include Company, Roofing, Home Improvement, Construction, and Solar.


  The Remi catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Remi''s developer surface includes authentication, engineering blog, support, and 26 more developer resources.'
plans:
- name: Remi Plans Pricing
  plan_count: 0
  slug: remi-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 0
  name: Remi Rate Limits
  slug: remi-rate-limits
rules:
- authorship: generated
  effective_rule_count: 114
  extends:
  - spectral:oas
  name: Remi API Rules
  rule_count: 73
  severity_counts:
    error: 66
    hint: 0
    info: 2
    warn: 5
  slug: remi-rules
score:
  band: developing
  composite: 43.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.96
      facet: regulatory
      mean: 16.6
      score: 29.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.62
  coverage:
    artifact_dirs: 23
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 29.8
    contract_governance: 22.0
    contract_quality: 82.5
    developer_ergonomics: 20.3
    discoverability: 66.1
    operational_transparency: 19.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 29.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Remi Authentication
  slug: remi-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Remi Domain Security
  slug: remi-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Remi Trust Center
  slug: remi-trust-center
  summary_line: SOC 2 Type II
skill_count: 3
skills:
- name: remi-approve-quote
  slug: remi-approve-quote
  url: https://artifacts.apis.io/remi/skills/remi-approve-quote.md
- name: remi-create-roof-job
  slug: remi-create-roof-job
  url: https://artifacts.apis.io/remi/skills/remi-create-roof-job.md
- name: remi-project-completion
  slug: remi-project-completion
  url: https://artifacts.apis.io/remi/skills/remi-project-completion.md
slug: remi
tags:
- Company
- Roofing
- Home Improvement
- Construction
- Solar
- Insurance Claims
- Partner API
website: https://www.remihq.com
---
