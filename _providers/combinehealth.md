---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  title: ''
  type: Compliance
  url: https://security.combinehealth.ai/
- group: agent
  href: https://artifacts.apis.io/combinehealth/llms/combinehealth-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/combinehealth-llms.txt
- group: other
  href: https://artifacts.apis.io/combinehealth/hosts/combinehealth-hosts.yml
  title: ''
  type: Hosts
  url: hosts/combinehealth-hosts.yml
- group: other
  href: https://artifacts.apis.io/combinehealth/vendors/combinehealth-vendors.yml
  title: ''
  type: Vendors
  url: vendors/combinehealth-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.combinehealth.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.combinehealth.ai/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.combinehealth.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/combinehealth
- group: auth
  href: https://artifacts.apis.io/combinehealth/security/combinehealth-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/combinehealth-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/combinehealth/security/combinehealth-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/combinehealth-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.combinehealth.ai/
coverage:
  checked: '2026-12-14'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract found on discovered API host.
  evidence:
  - status: 0
    url: https://api.combinehealth.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-14'
description: 'CombineHealth is a company surfaced via the API Evangelist harvest backlog (source: vc-portfolio; backed by y-combinator) and added to the network as a stub for full-pipeline profiling.'
image: https://www.combinehealth.ai/images/MetaImages/Meta-Homepage.webp
layout: provider
modified: '2026-12-14'
name: CombineHealth
nav: Providers
network: true
overview: 'CombineHealth is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Revenue Cycle Management, Healthcare AI, Coding Automation, Claim Management, and Denial Management.


  CombineHealth''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 11.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.5
      facet: regulatory
      mean: 16.6
      score: 13.3
      weight: 0.15
    base: 11.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.19
  coverage:
    artifact_dirs: 8
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 46.4
    operational_transparency: 4.8
  previous_composite: 11.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: CombineHealth Domain Security
  slug: combinehealth-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: CombineHealth Trust Center
  slug: combinehealth-trust-center
  summary_line: SOC 2, HIPAA
slug: combinehealth
tags:
- Revenue Cycle Management
- Healthcare AI
- Coding Automation
- Claim Management
- Denial Management
- Provider Billing
website: https://www.combinehealth.ai/
---
