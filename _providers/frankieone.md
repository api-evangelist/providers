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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 34
  human_in_the_loop: 1
  name: FrankieOne Agentic Access
  operation_count: 50
  slug: frankieone-agentic-access
  summary_line: 50 operations · 34 acting · 1 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.frankie.one
  baseurl_source: declared
  description: Manage audit entries
  name: FrankieOne Audit API
  slug: frankieone-audit-api
- baseURL: https://api.frankie.one
  baseurl_source: declared
  description: Manage hosted URLs for an individual
  name: FrankieOne HostedURL API
  slug: frankieone-hostedurl-api
- baseURL: https://api.frankie.one
  baseurl_source: declared
  description: Get a token and/or upload documents to initiate an IDV process
  name: FrankieOne IDV API
  slug: frankieone-idv-api
- baseURL: https://api.frankie.one
  baseurl_source: declared
  description: Manage documents for individuals
  name: FrankieOne Individual Documents API
  slug: frankieone-individual-documents-api
- baseURL: https://api.frankie.one
  baseurl_source: declared
  description: Manage individual entity records
  name: FrankieOne Individual Entities API
  slug: frankieone-individual-entities-api
- baseURL: https://api.frankie.one
  baseurl_source: declared
  description: Manage individual entity record elements
  name: FrankieOne Individual Entity Elements API
  slug: frankieone-individual-entity-elements-api
- baseURL: https://api.frankie.one
  baseurl_source: declared
  description: Manage individual profiles
  name: FrankieOne Individual Profiles API
  slug: frankieone-individual-profiles-api
- baseURL: https://api.frankie.one
  baseurl_source: declared
  description: Manage results for individuals
  name: FrankieOne Individual Results API
  slug: frankieone-individual-results-api
- baseURL: https://api.frankie.one
  baseurl_source: declared
  description: Manage risks associated with an individual
  name: FrankieOne Individual Risks API
  slug: frankieone-individual-risks-api
- baseURL: https://api.frankie.one
  baseurl_source: declared
  description: The Individual Workflows API from FrankieOne — 5 operation(s) for individual workflows.
  name: FrankieOne Individual Workflows API
  slug: frankieone-individual-workflows-api
- baseURL: https://api.frankie.one
  baseurl_source: declared
  description: The Matchlists API from FrankieOne — 6 operation(s) for matchlists.
  name: FrankieOne Matchlists API
  slug: frankieone-matchlists-api
- baseURL: https://api.frankie.one
  baseurl_source: declared
  description: Turn on/off ongoing monitoring for an individual entity
  name: FrankieOne Monitoring API
  slug: frankieone-monitoring-api
- baseURL: https://api.frankie.one
  baseurl_source: declared
  description: The Search API from FrankieOne — 1 operation(s) for search.
  name: FrankieOne Search API
  slug: frankieone-search-api
artifact_total: 37
collections:
- collection_type: open
  name: Core V2 API
  slug: open-core-v2
- collection_type: open
  name: Core V2 Audit API
  slug: open-frankieone-audit-api
- collection_type: open
  name: Core V2 Audit HostedURL API
  slug: open-frankieone-hostedurl-api
- collection_type: open
  name: Core V2 Audit IDV API
  slug: open-frankieone-idv-api
- collection_type: open
  name: Core V2 Audit Individual Documents API
  slug: open-frankieone-individual-documents-api
- collection_type: open
  name: Core V2 Audit Individual Entities API
  slug: open-frankieone-individual-entities-api
- collection_type: open
  name: Core V2 Audit Individual Entity Elements API
  slug: open-frankieone-individual-entity-elements-api
- collection_type: open
  name: Core V2 Audit Individual Profiles API
  slug: open-frankieone-individual-profiles-api
- collection_type: open
  name: Core V2 Audit Individual Results API
  slug: open-frankieone-individual-results-api
- collection_type: open
  name: Core V2 Audit Individual Risks API
  slug: open-frankieone-individual-risks-api
- collection_type: open
  name: Core V2 Audit Individual Workflows API
  slug: open-frankieone-individual-workflows-api
- collection_type: open
  name: Core V2 Audit Matchlists API
  slug: open-frankieone-matchlists-api
- collection_type: open
  name: Core V2 Audit Monitoring API
  slug: open-frankieone-monitoring-api
- collection_type: open
  name: Core V2 Audit Search API
  slug: open-frankieone-search-api
- collection_type: open
  name: KYC V2 API
  slug: open-kyc-v2
common:
- group: commercial
  href: https://artifacts.apis.io/frankieone/plans/frankieone-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/frankieone-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/frankieone/rate-limits/frankieone-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/frankieone-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/frankieone/finops/frankieone-finops.yml
  title: ''
  type: FinOps
  url: finops/frankieone-finops.yml
- group: other
  href: https://artifacts.apis.io/frankieone/capabilities/frankieone-capability-edges.yml
  title: FrankieOne Business Capability Map
  type: CapabilityMap
  url: capabilities/frankieone-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/frankieone/agentic-access/frankieone-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/frankieone-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/frankieone/security/frankieone-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/frankieone-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/frankieone/security/frankieone-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/frankieone-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/frankieone/authentication/frankieone-authentication.yml
  title: ''
  type: Authentication
  url: authentication/frankieone-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/FrankieFinancial
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/frankieone
- group: company
  title: ''
  type: Website
  url: https://www.frankieone.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.frankieone.com/
- group: start
  title: ''
  type: Signup
  url: https://www.frankieone.com/contact-us
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.frankieone.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://frankieone.com/frankieone-blog/rss.xml
created: '2025-02-08'
description: FrankieOne is an identity verification, compliance, and fraud prevention platform connecting applications to hundreds of global data sources through a single API for KYC, KYB, document IDV, ongoing monitoring, and matchlist management.
finops:
- has_sources: false
  method: generated
  name: FrankieOne Finops
  primary_unit: request
  service_category: API
  slug: frankieone-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/frankieone.png
layout: provider
modified: '2026-05-19'
name: FrankieOne
nav: Providers
network: true
overview: 'FrankieOne publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Audit API, HostedURL API, IDV API, and 10 more. Tagged areas include Identity Verification, KYC, KYB, AML, and Fraud Prevention.


  The FrankieOne catalog on APIs.io includes 2 Spectral governance rulesets.


  FrankieOne''s developer surface includes authentication, documentation, signup flow, engineering blog, and 11 more developer resources.'
plans:
- name: FrankieOne Plans Pricing
  plan_count: 3
  slug: frankieone-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 5
  name: FrankieOne Rate Limits
  slug: frankieone-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 0
  extends: []
  name: FrankieOne — core rules
  rule_count: 0
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 0
  slug: frankieone-core-rules
- authorship: unmarked
  effective_rule_count: 0
  extends: []
  name: FrankieOne — kyc rules
  rule_count: 0
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 0
  slug: frankieone-kyc-rules
score:
  band: thin
  composite: 31.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.08
      facet: regulatory
      mean: 15.1
      score: 14.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.09
  coverage:
    artifact_dirs: 16
    catalog_earned: 43.0
    catalog_earned_first_party: 0.0
    catalog_gap: 72.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 62.1
    developer_ergonomics: 14.0
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 31.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/frankieone/frankieone-2026-06-20T181611.png
security:
- kind: authentication
  name: FrankieOne Authentication
  slug: frankieone-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: FrankieOne Domain Security
  slug: frankieone-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: FrankieOne Trust Center
  slug: frankieone-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: frankieone
tags:
- Identity Verification
- KYC
- KYB
- AML
- Fraud Prevention
- Compliance
website: https://www.frankieone.com/
---
