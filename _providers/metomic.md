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
- group: agent
  href: https://artifacts.apis.io/metomic/well-known/metomic-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/metomic-well-known.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.metomic.io/
- group: design
  href: https://artifacts.apis.io/metomic/conformance/metomic-conformance.yml
  title: ''
  type: Conformance
  url: conformance/metomic-conformance.yml
- group: agent
  href: https://artifacts.apis.io/metomic/llms/metomic-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/metomic-llms.txt
- group: other
  href: https://artifacts.apis.io/metomic/hosts/metomic-hosts.yml
  title: ''
  type: Hosts
  url: hosts/metomic-hosts.yml
- group: other
  href: https://artifacts.apis.io/metomic/vendors/metomic-vendors.yml
  title: ''
  type: Vendors
  url: vendors/metomic-vendors.yml
- group: build
  href: https://artifacts.apis.io/metomic/packages/metomic-packages.yml
  title: ''
  type: SDKs
  url: packages/metomic-packages.yml
- group: build
  href: https://artifacts.apis.io/metomic/packages/metomic-packages.yml
  title: ''
  type: Packages
  url: packages/metomic-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.metomic.io/terms-and-conditions/
- group: start
  title: ''
  type: SignUp
  url: https://www.metomic.io/register/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.metomic.io/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.metomic.io/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://www.metomic.io/resource-category/press/
- group: docs
  title: ''
  type: Documentation
  url: https://www.metomic.io/resource-category/guides/
- group: company
  title: ''
  type: Blog
  url: https://www.metomic.io/resource-category/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/metomic
- group: auth
  href: https://artifacts.apis.io/metomic/security/metomic-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/metomic-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/metomic/security/metomic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/metomic-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.metomic.io
coverage:
  checked: '2026-12-16'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contracts were found on the provider's API host or documentation sites.
  evidence:
  - status: error
    url: https://api.metomic.io/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-15'
description: Metomic provides a data firewall platform designed to protect organizations from AI‑driven data leakage, prompt injection, and privacy breaches. Their solution secures data across LLM workflows, offers real‑time monitoring, policy enforcement, and compliance reporting, helping enterprises safely adopt generative AI while maintaining control over sensitive information.
image: https://www.metomic.io/assets/og-default.webp
layout: provider
modified: '2026-12-15'
name: Metomic
nav: Providers
network: true
overview: 'Metomic is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data Security, AI Compliance, Privacy, and Enterprise.


  Metomic''s developer surface includes signup flow, pricing, documentation, engineering blog, and 15 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 22.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.64
      facet: regulatory
      mean: 15.1
      score: 19.4
      weight: 0.15
    base: 22.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.66
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 57.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.7
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Metomic Domain Security
  slug: metomic-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Metomic Trust Center
  slug: metomic-trust-center
  summary_line: SOC 2, HIPAA, GDPR
slug: metomic
tags:
- Company
- Data Security
- AI Compliance
- Privacy
- Enterprise
website: https://www.metomic.io
---
