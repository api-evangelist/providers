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
  band: agent-aware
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
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Genvax Technologies Agentic Access
  operation_count: 8
  slug: genvax-technologies-agentic-access
  summary_line: 8 operations · 4 acting
api_count: 1
apis:
- description: API for Genvax Technologies as described in Swagger UI
  name: Genvax API
  slug: genvax-api
- baseURL: https://api.genvax.com
  baseurl_source: declared
  description: The Secure API from Genvax Technologies, for secure.
  name: Genvax Technologies Secure API
  slug: genvax-technologies-secure-api
- baseURL: https://api.genvax.com
  baseurl_source: declared
  description: The sequences API from Genvax Technologies, for sequences.
  name: Genvax Technologies Sequences API
  slug: genvax-technologies-sequences-api
- baseURL: https://api.genvax.com
  baseurl_source: declared
  description: The Status API from Genvax Technologies, for status.
  name: Genvax Technologies Status API
  slug: genvax-technologies-status-api
- baseURL: https://api.genvax.com
  baseurl_source: declared
  description: The Unsecure API from Genvax Technologies, for unsecure.
  name: Genvax Technologies Unsecure API
  slug: genvax-technologies-unsecure-api
artifact_total: 9
common:
- group: agent
  href: https://artifacts.apis.io/genvax-technologies/agentic-access/genvax-technologies-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/genvax-technologies-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/genvax-technologies/rules/genvax-technologies-rules.yml
  title: ''
  type: Spectral
  url: rules/genvax-technologies-rules.yml
- group: design
  href: https://artifacts.apis.io/genvax-technologies/vocabulary/genvax-technologies-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/genvax-technologies-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/genvax-technologies/errors/genvax-technologies-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/genvax-technologies-problem-types.yml
- group: design
  href: https://artifacts.apis.io/genvax-technologies/conformance/genvax-technologies-conformance.yml
  title: ''
  type: Conformance
  url: conformance/genvax-technologies-conformance.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.genvax.com/tos.html
- group: auth
  href: https://artifacts.apis.io/genvax-technologies/authentication/genvax-technologies-authentication.yml
  title: ''
  type: Authentication
  url: authentication/genvax-technologies-authentication.yml
- group: other
  href: https://artifacts.apis.io/genvax-technologies/hosts/genvax-technologies-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/genvax-technologies-hosts.yml
- group: other
  href: https://artifacts.apis.io/genvax-technologies/vendors/genvax-technologies-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/genvax-technologies-vendors.yml
- group: auth
  href: https://artifacts.apis.io/genvax-technologies/security/genvax-technologies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/genvax-technologies-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://genvax.com
created: '2026-12-02'
description: 'Genvax Technologies is a company surfaced via the API Evangelist harvest backlog (source: secondary-market) and added to the network as a stub for full-pipeline profiling.'
image: https://www.genvax.com/images/Screen_Shot_2022-11-29_at_8.18.49_AM-removebg-preview.png
layout: provider
modified: '2026-12-02'
name: Genvax Technologies
nav: Providers
network: true
overview: 'Genvax Technologies publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Secure API, Sequences API, Status API, and 2 more. Tagged areas include mRNA Vaccines, Animal Health, Livestock, and Biotechnology.


  The Genvax Technologies catalog on APIs.io includes 1 Spectral governance ruleset.


  Genvax Technologies'' developer surface includes authentication and 10 more developer resources.'
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 72
  extends:
  - spectral:oas
  name: Genvax Technologies API Rules
  rule_count: 31
  severity_counts:
    error: 29
    hint: 0
    info: 1
    warn: 1
  slug: genvax-technologies-rules
score:
  band: emerging
  composite: 22.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.14
      facet: regulatory
      mean: 12.1
      score: 13.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 23.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.83
  coverage:
    artifact_dirs: 16
    catalog_earned: 32.8
    catalog_earned_first_party: 0.0
    catalog_gap: 82.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 21.9
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 47.7
    developer_ergonomics: 11.6
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 0.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 13.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/genvax-technologies/genvax-technologies-2026-12-08T211740.png
security:
- kind: authentication
  name: Genvax Technologies Authentication
  slug: genvax-technologies-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Genvax Technologies Domain Security
  slug: genvax-technologies-domain-security
  summary_line: TLSv1.3 · DMARC
slug: genvax-technologies
tags:
- mRNA Vaccines
- Animal Health
- Livestock
- Biotechnology
website: https://genvax.com
---
