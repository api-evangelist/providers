---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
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
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.3
  scored_at: '2026-12-12'
api_count: 3
apis:
- baseURL: https://api.confidentcannabis.com
  baseurl_source: declared
  description: Client organization information
  name: Confident Cannabis Client Info API
  slug: confident-cannabis-client-info-api
- baseURL: https://api.confidentcannabis.com
  baseurl_source: declared
  description: Client relationship management
  name: Confident Cannabis Clients API
  slug: confident-cannabis-clients-api
- baseURL: https://api.confidentcannabis.com
  baseurl_source: declared
  description: The Lab Info API from Confident Cannabis — 1 operation(s) for lab info.
  name: Confident Cannabis Lab Info API
  slug: confident-cannabis-lab-info-api
- baseURL: https://api.confidentcannabis.com
  baseurl_source: declared
  description: View associated labs
  name: Confident Cannabis Labs API
  slug: confident-cannabis-labs-api
- baseURL: https://api.confidentcannabis.com
  baseurl_source: declared
  description: Order lifecycle state transitions
  name: Confident Cannabis Order Status API
  slug: confident-cannabis-order-status-api
- baseURL: https://api.confidentcannabis.com
  baseurl_source: declared
  description: View orders and order details
  name: Confident Cannabis Orders API
  slug: confident-cannabis-orders-api
- baseURL: https://api.confidentcannabis.com
  baseurl_source: declared
  description: Reference data for sample metadata
  name: Confident Cannabis Reference Data API
  slug: confident-cannabis-reference-data-api
- baseURL: https://api.confidentcannabis.com
  baseurl_source: declared
  description: Upload sample images and documents
  name: Confident Cannabis Sample Files API
  slug: confident-cannabis-sample-files-api
- baseURL: https://api.confidentcannabis.com
  baseurl_source: declared
  description: View samples and test results
  name: Confident Cannabis Samples API
  slug: confident-cannabis-samples-api
- baseURL: https://api.confidentcannabis.com
  baseurl_source: declared
  description: Submit and manage test results
  name: Confident Cannabis Test Results API
  slug: confident-cannabis-test-results-api
artifact_total: 29
collections:
- collection_type: open
  name: Clients Client Info API
  slug: open-confident-cannabis-client-info-api
- collection_type: open
  name: Client Info Clients API
  slug: open-confident-cannabis-clients-api
- collection_type: open
  name: Clients Client Info Lab Info API
  slug: open-confident-cannabis-lab-info-api
- collection_type: open
  name: Clients Client Info Labs API
  slug: open-confident-cannabis-labs-api
- collection_type: open
  name: Clients Client Info Order Status API
  slug: open-confident-cannabis-order-status-api
- collection_type: open
  name: Clients Client Info Orders API
  slug: open-confident-cannabis-orders-api
- collection_type: open
  name: Clients Client Info Reference Data API
  slug: open-confident-cannabis-reference-data-api
- collection_type: open
  name: Clients Client Info Sample Files API
  slug: open-confident-cannabis-sample-files-api
- collection_type: open
  name: Clients Client Info Samples API
  slug: open-confident-cannabis-samples-api
- collection_type: open
  name: Clients Client Info Test Results API
  slug: open-confident-cannabis-test-results-api
common:
- group: commercial
  href: https://artifacts.apis.io/confident-cannabis/plans/confident-cannabis-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/confident-cannabis-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/confident-cannabis/capabilities/confident-cannabis-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/confident-cannabis-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/confident-cannabis/overlays/confident-cannabis-client-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/confident-cannabis-client-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.confidentlims.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://confidentlims.readme.io/
- group: docs
  title: ''
  type: Documentation
  url: https://confidentlims.readme.io/
- group: docs
  title: ''
  type: APIReference
  url: https://confidentlims.readme.io/reference
- group: auth
  href: https://artifacts.apis.io/confident-cannabis/authentication/confident-cannabis-authentication.yml
  title: ''
  type: Authentication
  url: authentication/confident-cannabis-authentication.yml
- group: auth
  href: https://artifacts.apis.io/confident-cannabis/security/confident-cannabis-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/confident-cannabis-domain-security.yml
- group: design
  href: https://artifacts.apis.io/confident-cannabis/errors/confident-cannabis-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/confident-cannabis-problem-types.yml
- group: design
  href: https://artifacts.apis.io/confident-cannabis/conventions/confident-cannabis-conventions.yml
  title: ''
  type: Conventions
  url: conventions/confident-cannabis-conventions.yml
- group: design
  href: https://artifacts.apis.io/confident-cannabis/lifecycle/confident-cannabis-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/confident-cannabis-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/confident-cannabis/data-model/confident-cannabis-data-model.yml
  title: ''
  type: DataModel
  url: data-model/confident-cannabis-data-model.yml
- group: design
  href: https://artifacts.apis.io/confident-cannabis/conformance/confident-cannabis-conformance.yml
  title: ''
  type: Conformance
  url: conformance/confident-cannabis-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.confidentlims.com/ai-info
- group: agent
  href: https://artifacts.apis.io/confident-cannabis/well-known/confident-cannabis-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/confident-cannabis-well-known.yml
- group: agent
  href: https://artifacts.apis.io/confident-cannabis/mcp/confident-cannabis-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/confident-cannabis-mcp.yml
- group: agent
  href: https://artifacts.apis.io/confident-cannabis/llms/confident-cannabis-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/confident-cannabis-llms.txt
- group: agent
  href: https://artifacts.apis.io/confident-cannabis/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ConfidentCannabis
- group: company
  title: ''
  type: Blog
  url: https://www.confidentlims.com/blog
- group: operate
  title: ''
  type: Support
  url: https://help.confidentlims.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.confidentlims.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://accounts.confidentlims.com/register
- group: start
  title: ''
  type: Login
  url: https://accounts.confidentlims.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.confidentlims.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.confidentlims.com/privacy
- group: commercial
  href: https://artifacts.apis.io/confident-cannabis/terms/confident-cannabis-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/confident-cannabis-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/confident-cannabis/privacy/confident-cannabis-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/confident-cannabis-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/confident-cannabis/compliance/confident-cannabis-compliance.yml
  title: ''
  type: Attestations
  url: compliance/confident-cannabis-compliance.yml
- group: other
  href: https://artifacts.apis.io/confident-cannabis/eligibility/confident-cannabis-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/confident-cannabis-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/confident-cannabis/ai-preferences/confident-cannabis-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/confident-cannabis-ai-preferences.yml
created: '2026-07-17'
description: Confident Cannabis (CC Software LLC, operating as Confident LIMS) is a cloud-based Laboratory Information Management System for analytical testing labs and their clients across cannabis and hemp, food and beverage, environmental, agriculture, nutraceuticals, cosmetics, oil and gas, and industrial chemical testing. Its public v0 REST API lets labs manage samples, orders, and the order-status lifecycle, submit per-compound test results, and upload Certificates of Analysis, while testing clients read their labs, orders, samples, and results. Authentication is API-key based with optional HMAC-SHA256 request signing. Founded 2015 and backed by Bullpen Capital, the platform serves 100+ labs and 15,000+ active testing clients.
finops:
- has_sources: true
  method: derived
  name: Confident Cannabis Finops
  primary_unit: 0-999 sample-assays
  service_category: ''
  slug: confident-cannabis-finops
  template: false
image: https://cdn.prod.website-files.com/64d6509bb299ffdf28c03cc4/65005f8fc24b671e1c5f5e68_webclip.jpg
layout: provider
modified: '2026-07-18'
name: Confident Cannabis
nav: Providers
network: true
overview: 'Confident Cannabis publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Client Info API, Clients API, Lab Info API, and 7 more. Tagged areas include Company, Cannabis, Laboratory, LIMS, and Testing.


  The Confident Cannabis catalog on APIs.io includes 1 Spectral governance ruleset.


  Confident Cannabis'' developer surface includes documentation, API reference, authentication, engineering blog, support, pricing, signup flow, and 25 more developer resources.'
plans:
- name: Confident Cannabis Plans Pricing
  plan_count: 18
  slug: confident-cannabis-plans-pricing
- name: Confident Cannabis Price Estimates
  plan_count: 0
  slug: confident-cannabis-price-estimates
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Confident Cannabis API Rules
  rule_count: 61
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 2
  slug: confident-cannabis-rules
score:
  band: developing
  composite: 48.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.01
      facet: regulatory
      mean: 12.1
      score: 18.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.01
  coverage:
    artifact_dirs: 33
    catalog_earned: 59.5
    catalog_earned_first_party: 12.0
    catalog_gap: 55.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.1
  facets:
    access_clarity: 80.9
    contract_governance: 31.8
    contract_quality: 60.7
    developer_ergonomics: 20.3
    discoverability: 78.6
    operational_transparency: 4.8
  previous_composite: 48.1
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 18.8
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/confident-cannabis/confident-cannabis-2026-07-25T210247.png
security:
- kind: authentication
  name: Confident Cannabis Authentication
  slug: confident-cannabis-authentication
  summary_line: apiKey · 3 schemes
- kind: domain-security
  name: Confident Cannabis Domain Security
  slug: confident-cannabis-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Retrieve test orders and results as a Confident Cannabis client
  slug: confident-cannabis-client-retrieve-results
- name: Manage the Confident Cannabis order status lifecycle
  slug: confident-cannabis-order-lifecycle
- name: Submit lab test results on Confident Cannabis
  slug: confident-cannabis-submit-lab-results
slug: confident-cannabis
tags:
- Company
- Cannabis
- Laboratory
- LIMS
- Testing
- Compliance
- Certificate of Analysis
- Life Sciences
website: https://www.confidentlims.com
---
