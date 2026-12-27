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
  href: https://artifacts.apis.io/smud-org/security/smud-org-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/smud-org-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/smud-org/well-known/smud-org-myaccount-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/smud-org-myaccount-security.txt
- group: agent
  href: https://artifacts.apis.io/smud-org/well-known/smud-org-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/smud-org-well-known.yml
- group: other
  href: https://artifacts.apis.io/smud-org/hosts/smud-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/smud-org-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.smud.org/Corporate/Privacy-policy/Terms-and-conditions
- group: start
  title: ''
  type: SignUp
  url: https://myaccount.smud.org/register
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.smud.org/Corporate/Privacy-policy
- group: start
  title: ''
  type: GettingStarted
  url: https://www.smud.org/Going-Green/Solar-for-Your-Home/Getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://www.smud.org/Rate-Information/Low-income-and-nonprofits/Documentation
- group: auth
  href: https://artifacts.apis.io/smud-org/security/smud-org-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/smud-org-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/smud-org/security/smud-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/smud-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.smud.org
- group: start
  title: My Account (customer portal)
  type: Portal
  url: https://myaccount.smud.org
- group: other
  title: ''
  type: Sitemap
  url: https://www.smud.org/sitemap.xml
- group: commercial
  href: https://artifacts.apis.io/smud-org/terms/smud-org-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/smud-org-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/smud-org/privacy/smud-org-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/smud-org-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/smud-org/eligibility/smud-org-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/smud-org-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/smud-org/data-license/smud-org-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/smud-org-data-license.yml
coverage:
  checked: '2026-10-13'
  detail: Probed api, developer, data and opendata subdomains of smud.org (no DNS / no response); www.smud.org Green-Button and Open-data paths return a soft-404 shell; the 836-URL English sitemap lists no Green Button, developer, API or open-data page. Contract discovery found no OpenAPI, AsyncAPI, GraphQL or MCP. Customer energy data is reachable only through the myaccount.smud.org customer portal.
  evidence:
  - status: unresolved
    url: https://api.smud.org/
  - status: unresolved
    url: https://developer.smud.org/
  - status: 200
    url: https://www.smud.org/
  reason: no-developer-program
  state: none
created: '2026-10-13'
description: Sacramento Municipal Utility District (SMUD) is the community-owned, not-for-profit electric utility serving Sacramento County, California. It publishes no public developer API, OpenAPI contract, open data portal, or Green Button Connect My Data developer program on its own domains as of 2026-10-13.
layout: provider
modified: '2026-10-13'
name: Sacramento Municipal Utility District (SMUD)
nav: Providers
network: true
overview: 'Sacramento Municipal Utility District (SMUD) is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Utilities, and Electricity.


  Sacramento Municipal Utility District (SMUD)''s developer surface includes signup flow, getting-started guide, documentation, developer portal, and 14 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 20.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.65
      facet: regulatory
      mean: 13.2
      score: 17.5
      weight: 0.15
    base: 19.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.64
  coverage:
    artifact_dirs: 10
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 46.4
    operational_transparency: 9.5
  previous_composite: 20.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 17.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/smud-org/smud-org-2026-11-03T143402.png
security:
- kind: domain-security
  name: Sacramento Municipal Utility District (SMUD) Domain Security
  slug: smud-org-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Sacramento Municipal Utility District (SMUD) Vulnerability Disclosure
  slug: smud-org-vulnerability-disclosure
  summary_line: no policy recorded
slug: smud-org
tags:
- Company
- Energy
- Utilities
- Electricity
website: https://www.smud.org
---
