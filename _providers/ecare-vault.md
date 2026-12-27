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
api_count: 1
apis:
- description: Integration APIs for eCare Vault as documented in the developer portal.
  name: eCare Vault API
  slug: ecare-vault-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/ecare-vault/hosts/ecare-vault-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ecare-vault-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://support.ecarevault.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ecarevault.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/eCareVault
- group: auth
  href: https://artifacts.apis.io/ecare-vault/security/ecare-vault-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ecare-vault-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ecarevault.com/
- group: company
  title: ''
  type: Blog
  url: https://ecarevault.com/blogs/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://downloads.ecarevault.com/downloads/eCare+Vault+-+Privacy+Policy.pdf
- group: commercial
  title: ''
  type: TermsOfService
  url: https://downloads.ecarevault.com/downloads/eCare+Vault+-+Terms+of+Service.pdf
coverage:
  checked: '2026-12-01'
  detail: Documentation is served as a Docusaurus JavaScript‑rendered site with no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://docs.ecarevault.com/aaicama/v1/api-ref/ecare-vault-integration-apis
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-30'
description: eCare Vault provides a privacy‑compliant, system‑agnostic collaboration layer for public‑sector social service agencies. It connects teams in real time, breaking down silos between existing case‑management, Medicaid, and health‑information systems. By overlaying a secure communication hub, it improves outcomes, reduces compliance risk, and enables coordinated person‑centered care across state and local organizations.
layout: provider
modified: '2026-11-30'
name: eCare Vault
nav: Providers
network: true
overview: 'eCare Vault is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Social Services, Collaboration, Healthcare, and Public Sector.


  eCare Vault''s developer surface includes support, documentation, engineering blog, and 6 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 12.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 12.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.13
  coverage:
    artifact_dirs: 9
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 53.6
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: eCare Vault Domain Security
  slug: ecare-vault-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: ecare-vault
tags:
- Company
- Social Services
- Collaboration
- Healthcare
- Public Sector
website: https://ecarevault.com/
---
