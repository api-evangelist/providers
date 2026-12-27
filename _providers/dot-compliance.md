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
    dynamic_client_registration: true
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
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Dot Compliance, as described on the company website.
  name: Dot Compliance API
  slug: dot-compliance-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/dot-compliance/llms/dot-compliance-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dot-compliance-llms.txt
- group: other
  href: https://artifacts.apis.io/dot-compliance/hosts/dot-compliance-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dot-compliance-hosts.yml
- group: other
  href: https://artifacts.apis.io/dot-compliance/vendors/dot-compliance-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dot-compliance-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.dotcompliance.com/terms-conditions/
- group: operate
  title: ''
  type: Support
  url: https://www.dotcompliance.com/help-center/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dotcompliance.com/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://www.dotcompliance.com/blog/
- group: auth
  href: https://artifacts.apis.io/dot-compliance/security/dot-compliance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dot-compliance-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.dotcompliance.com/
- group: commercial
  href: https://artifacts.apis.io/dot-compliance/terms/dot-compliance-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dot-compliance-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dot-compliance/privacy/dot-compliance-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dot-compliance-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/dot-compliance/eligibility/dot-compliance-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/dot-compliance-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/dot-compliance/ai-preferences/dot-compliance-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/dot-compliance-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/dot-compliance/data-license/dot-compliance-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/dot-compliance-data-license.yml
coverage:
  checked: '2026-10-24'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on the provider's documented hosts.
  evidence:
  - status: error
    url: https://api.dotcompliance.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-24'
description: Dot Compliance provides an AI‑powered electronic quality management system (eQMS) built on the Salesforce platform for life sciences organizations. The solution includes modules for document control, CAPA, training, audit, supplier quality, risk and equipment management, and supports regulatory standards such as 21 CFR Part 11, ISO 9001 and ISO 13485.
image: https://www.dotcompliance.com/wp-content/uploads/2025/03/Group-607-1024x691.png
layout: provider
modified: '2026-10-24'
name: Dot Compliance
nav: Providers
network: true
overview: 'Dot Compliance is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include eQMS, Quality Management, Life Sciences, Pharmaceuticals, and Biotechnology.


  Dot Compliance''s developer surface includes support, engineering blog, and 12 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 13.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 14.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.57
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
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 13.6
  provenance:
    mcp: unknown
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
screenshot: https://apis.io/screenshots/dot-compliance/dot-compliance-2026-11-03T130950.png
security:
- kind: domain-security
  name: Dot Compliance Domain Security
  slug: dot-compliance-domain-security
  summary_line: TLSv1.3 · DMARC
slug: dot-compliance
tags:
- eQMS
- Quality Management
- Life Sciences
- Pharmaceuticals
- Biotechnology
- Medical Devices
- Compliance
- Salesforce
website: https://www.dotcompliance.com/
---
