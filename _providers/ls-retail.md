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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 13.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Developer portal for LS Retail services
  name: LS Retail API
  slug: ls-retail-api
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/ls-retail/conformance/ls-retail-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ls-retail-conformance.yml
- group: other
  href: https://artifacts.apis.io/ls-retail/wsdl/omniwrapper.wsdl
  title: ''
  type: WSDL
  url: wsdl/omniwrapper.wsdl
- group: agent
  href: https://artifacts.apis.io/ls-retail/llms/ls-retail-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ls-retail-llms.txt
- group: agent
  href: https://artifacts.apis.io/ls-retail/well-known/ls-retail-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ls-retail-well-known.yml
- group: other
  href: https://artifacts.apis.io/ls-retail/hosts/ls-retail-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ls-retail-hosts.yml
- group: other
  href: https://artifacts.apis.io/ls-retail/vendors/ls-retail-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ls-retail-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lsretail.com/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://help.lsretail.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lsretail.com/privacy-policy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.lsretail.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lsretail
- group: auth
  href: https://artifacts.apis.io/ls-retail/security/ls-retail-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ls-retail-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.lsretail.com
- group: company
  title: ''
  type: Blog
  url: https://www.lsretail.com/resources
- group: docs
  title: ''
  type: Documentation
  url: https://www.lsretail.com/resources
- group: commercial
  href: https://artifacts.apis.io/ls-retail/terms/ls-retail-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ls-retail-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ls-retail/privacy/ls-retail-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ls-retail-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ls-retail/eligibility/ls-retail-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ls-retail-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ls-retail/ai-preferences/ls-retail-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ls-retail-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ls-retail/data-license/ls-retail-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ls-retail-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://www.lsretail.com/mcp
  - status: 200
    url: https://www.lsretail.com
  reason: no-developer-program
  state: none
created: '2026-10-13'
description: LS Retail provides modular point‑of‑sale (POS) and business management software solutions for retail, hospitality, and other industries. Their flagship LS Central platform integrates POS, inventory, e‑commerce, and analytics, enabling seamless operations across stores, restaurants, hotels, pharmacies, and forecourts. LS Retail serves global brands with cloud‑enabled, Microsoft Dynamics‑based solutions, offering extensive customization, scalability, and support for omnichannel experiences.
image: https://www.lsretail.com/hubfs/SEO-hompage-ls-retail.jpg
layout: provider
modified: '2026-10-13'
name: LS Retail
nav: Providers
network: true
overview: 'LS Retail is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Retail, Point-of-Sale, Business Management, Microsoft Dynamics, and Omnichannel.


  LS Retail''s developer surface includes support, engineering blog, documentation, and 17 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 22.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 21.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.51
  coverage:
    artifact_dirs: 17
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 75.0
    operational_transparency: 4.8
  previous_composite: 22.5
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ls-retail/ls-retail-2026-11-03T135104.png
security:
- kind: domain-security
  name: LS Retail Domain Security
  slug: ls-retail-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ls-retail
tags:
- Retail
- Point-of-Sale
- Business Management
- Microsoft Dynamics
- Omnichannel
- Software
website: https://www.lsretail.com
---
