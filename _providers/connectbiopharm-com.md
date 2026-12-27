---
access_model:
  confidence: low
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
    cli: false
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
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
  score: 4.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/connectbiopharm-com/llms/connectbiopharm-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/connectbiopharm-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/connectbiopharm-com/mcp/connectbiopharm-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/connectbiopharm-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/connectbiopharm-com/hosts/connectbiopharm-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/connectbiopharm-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/connectbiopharm-com/vendors/connectbiopharm-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/connectbiopharm-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/connectbiopharm-com/security/connectbiopharm-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/connectbiopharm-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://connectbiopharm.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.connectbiopharma.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.connectbiopharma.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/connectbiopharm-com/terms/connectbiopharm-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/connectbiopharm-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/connectbiopharm-com/privacy/connectbiopharm-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/connectbiopharm-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/connectbiopharm-com/eligibility/connectbiopharm-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/connectbiopharm-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/connectbiopharm-com/data-license/connectbiopharm-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/connectbiopharm-com-data-license.yml
coverage:
  checked: '2026-10-29'
  detail: Connect Biopharm appears to be a biotech company with no public API.
  evidence:
  - status: 200
    url: https://www.connectbiopharma.com/
  reason: not-a-software-company
  state: none
created: '2026-10-28'
description: Connect Biopharma is a clinical‑stage biopharmaceutical company focused on developing next‑generation therapeutics for inflammatory diseases, primarily asthma and COPD. Based in San Diego, CA, the company advances its pipeline of novel molecules such as Rademikibart (CBP‑201) to improve patients’ lives.
image: https://static.wixstatic.com/media/a881ab_c4b1474f08774509b21f4747716be9b4~mv2.jpg/v1/fill/w_147,h_41,al_c,q_80,usm_0.66_1.00_0.01,blur_2,enc_avif,quality_auto/Connect_Logo_CMYK.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at www.connectbiopharma.com.
  name: connectbiopharm MCP Server
  slug: connectbiopharm-com-mcp-yml
modified: '2026-10-28'
name: connectbiopharm
nav: Providers
network: true
overview: connectbiopharm is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biopharma, Clinical Stage, Asthma, and COPD.
plans:
- name: connectbiopharm Plans Pricing
  plan_count: 0
  slug: connectbiopharm-com-plans-pricing
random_paper: 0
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 11.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.15
  coverage:
    artifact_dirs: 25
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
    developer_ergonomics: 0.0
    discoverability: 58.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.1
  provenance:
    conformance: unknown
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/connectbiopharm-com/connectbiopharm-com-2026-11-03T125109.png
security:
- kind: authentication
  name: connectbiopharm Authentication
  slug: connectbiopharm-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: connectbiopharm Domain Security
  slug: connectbiopharm-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: connectbiopharm-com
tags:
- Company
- Biopharma
- Clinical Stage
- Asthma
- COPD
- Inflammatory Diseases
website: https://connectbiopharm.com
---
