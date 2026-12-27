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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  title: ''
  type: Compliance
  url: https://www.affogata.com/
- group: agent
  href: https://artifacts.apis.io/affogata-com/llms/affogata-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/affogata-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/affogata-com/well-known/affogata-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/affogata-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/affogata-com/hosts/affogata-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/affogata-com-hosts.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/affogata
- group: auth
  href: https://artifacts.apis.io/affogata-com/security/affogata-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/affogata-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/affogata-com/security/affogata-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/affogata-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.affogata.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.affogata.com/platform
- group: docs
  title: ''
  type: APIReference
  url: https://www.affogata.com/mcp
- group: start
  title: ''
  type: GettingStarted
  url: https://www.affogata.com/how-to
- group: company
  title: ''
  type: Blog
  url: https://www.affogata.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.affogata.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.affogata.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/affogata-com/terms/affogata-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/affogata-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/affogata-com/privacy/affogata-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/affogata-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/affogata-com/compliance/affogata-com-compliance.yml
  title: ''
  type: Attestations
  url: compliance/affogata-com-compliance.yml
- group: other
  href: https://artifacts.apis.io/affogata-com/eligibility/affogata-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/affogata-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/affogata-com/data-license/affogata-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/affogata-com-data-license.yml
coverage:
  checked: '2026-10-31'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found after probing common spec URLs on the provider’s API hosts.
  evidence:
  - status: 0
    url: https://api.affogata.com/openapi.json
  - status: 404
    url: https://app.affogata.com/openapi.json
  - status: 301
    url: https://www.affogata.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-31'
description: Affogata provides an insights platform that transforms unstructured data into actionable, real‑time intelligence for research, product, data and AI teams. Their solution offers public benchmarks, AI‑ready data, and a managed API layer that enables enterprises to govern, audit, and integrate noisy data sources across industries, supporting use cases from market research to AI agent training.
image: https://www.affogata.com/wp-content/uploads/2026/10/affogata-og-default.png
layout: provider
modified: '2026-10-31'
name: Affogata
nav: Providers
network: true
overview: 'Affogata is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Data, Insights, Platform, and Enterprise.


  Affogata''s developer surface includes documentation, API reference, getting-started guide, engineering blog, and 15 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 21.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 21.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.91
  coverage:
    artifact_dirs: 16
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 55.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/affogata-com/affogata-com-2026-12-08T091454.png
security:
- kind: domain-security
  name: Affogata Domain Security
  slug: affogata-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Affogata Trust Center
  slug: affogata-com-trust-center
  summary_line: ISO 27001, GDPR
slug: affogata-com
tags:
- Artificial Intelligence
- Data
- Insights
- Platform
- Enterprise
- Company
website: https://www.affogata.com/
---
