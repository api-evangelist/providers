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
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/feelvaleo-com/llms/feelvaleo-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/feelvaleo-com-llms.txt
- group: other
  href: https://artifacts.apis.io/feelvaleo-com/hosts/feelvaleo-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/feelvaleo-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/feelvaleo-com/vendors/feelvaleo-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/feelvaleo-com-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.feelvaleo.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://feelvaleo.com/en-ae/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://feelvaleo.com/en-ae/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://feelvaleo.com/en-ae/blog/gut-skin
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/FeelValeo
- group: auth
  href: https://artifacts.apis.io/feelvaleo-com/security/feelvaleo-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/feelvaleo-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://feelvaleo.com
- group: commercial
  href: https://artifacts.apis.io/feelvaleo-com/terms/feelvaleo-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/feelvaleo-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/feelvaleo-com/privacy/feelvaleo-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/feelvaleo-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/feelvaleo-com/eligibility/feelvaleo-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/feelvaleo-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/feelvaleo-com/ai-preferences/feelvaleo-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/feelvaleo-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/feelvaleo-com/data-license/feelvaleo-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/feelvaleo-com-data-license.yml
coverage:
  checked: '2026-10-25'
  detail: No API documentation or contract was found after probing known hosts.
  evidence:
  - status: 404
    url: https://api.feelvaleo.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-10-25'
description: Valeo provides on-demand home healthcare and lab test services across the UAE, Saudi Arabia, Qatar, and Kuwait. Their platform offers 24/7 access to doctors, IV drips, lab testing at home, and personalized care programs, serving over 1 million orders and achieving a 94% user satisfaction rate. The company emphasizes certified professionals, multilingual support, and a seamless digital experience through mobile apps and social channels.
image: https://d25uasl7utydze.cloudfront.net/assets/valeo.jpg
layout: provider
modified: '2026-10-25'
name: Valeo
nav: Providers
network: true
overview: 'Valeo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Home Care, Lab Testing, and United Arab Emirates.


  Valeo''s developer surface includes engineering blog and 14 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 14.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.22
      facet: regulatory
      mean: 12.1
      score: 10.6
      weight: 0.15
    base: 14.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.06
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - kuwait
    - qatar
    - saudi-arabia
    - united-arab-emirates
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 14.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/feelvaleo-com/feelvaleo-com-2026-11-03T131922.png
security:
- kind: domain-security
  name: Valeo Domain Security
  slug: feelvaleo-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: feelvaleo-com
tags:
- Company
- Healthcare
- Home Care
- Lab Testing
- United Arab Emirates
- Saudi Arabia
- Qatar
- Kuwait
website: https://feelvaleo.com
---
