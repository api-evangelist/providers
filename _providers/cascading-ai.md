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
  href: https://artifacts.apis.io/cascading-ai/well-known/cascading-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cascading-ai-well-known.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.cascading.ai/
- group: other
  href: https://artifacts.apis.io/cascading-ai/hosts/cascading-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cascading-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/cascading-ai/vendors/cascading-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cascading-ai-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cascading.ai/
- group: company
  title: ''
  type: Newsroom
  url: https://www.cascading.ai/resources/newsroom
- group: other
  title: ''
  type: Leadership
  url: https://www.cascading.ai/team/adlon-adams
- group: auth
  href: https://artifacts.apis.io/cascading-ai/security/cascading-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/cascading-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/cascading-ai/security/cascading-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cascading-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cascading.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.cascading.ai/news/how-ai-is-quickly-overhauling-one-segment-of-sba-lending
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cascading.ai/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cascading.ai/legal/privacy-policy
- group: operate
  title: ''
  type: Support
  url: mailto:support@mycasca.com
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://status.cascading.ai/mcp
  - status: 200
    url: https://www.cascading.ai/
  reason: no-developer-program
  state: none
created: '2026-12-13'
description: Casca provides an AI‑native loan origination platform that automates up to 90% of manual effort for business loans. By integrating with FDIC‑insured banks and non‑bank lenders, Casca’s solution streamlines application, credit analysis, and underwriting through a modern API‑first architecture. The platform offers tools such as an online application portal, AI loan assistant, credit analysis engine, and applicant portal, enabling lenders to increase loan growth, operational efficiency, and speed‑to‑market while maintaining security and compliance.
image: https://cdn.prod.website-files.com/67c98d2f9846e7accf3aeebc/68a3a9334e46d625b2c83799_og.png
layout: provider
modified: '2026-12-13'
name: Casca
nav: Providers
network: true
overview: 'Casca is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Fintech, Artificial Intelligence, Lending, Loan Origination, and Business Loans.


  Casca''s developer surface includes engineering blog, support, and 12 more developer resources.'
random_paper: 12
score:
  band: emerging
  composite: 14.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.0
      facet: regulatory
      mean: 15.1
      score: 15.1
      weight: 0.15
    base: 14.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.4
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 51.8
    operational_transparency: 14.3
  previous_composite: 14.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Casca Domain Security
  slug: cascading-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Casca Trust Center
  slug: cascading-ai-trust-center
  summary_line: SOC 2
slug: cascading-ai
tags:
- Fintech
- Artificial Intelligence
- Lending
- Loan Origination
- Business Loans
website: https://www.cascading.ai/
---
