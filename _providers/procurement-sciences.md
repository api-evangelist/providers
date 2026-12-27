---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/procurement-sciences/plans/procurement-sciences-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/procurement-sciences-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/procurement-sciences/security/procurement-sciences-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/procurement-sciences-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.procurementsciences.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.procurementsciences.com/platform
- group: commercial
  title: ''
  type: Pricing
  url: https://www.procurementsciences.com/request-pricing
- group: company
  title: ''
  type: Blog
  url: https://www.procurementsciences.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.procurementsciences.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.procurementsciences.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.procurementsciences.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/procurement-sciences/security/procurement-sciences-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/procurement-sciences-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.procurementsciences.com/platform/security
- group: auth
  title: ''
  type: Security
  url: https://www.procurementsciences.com/platform/security
- group: agent
  href: https://artifacts.apis.io/procurement-sciences/llms/procurement-sciences-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/procurement-sciences-llms.txt
- group: commercial
  href: https://artifacts.apis.io/procurement-sciences/terms/procurement-sciences-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/procurement-sciences-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/procurement-sciences/privacy/procurement-sciences-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/procurement-sciences-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/procurement-sciences/compliance/procurement-sciences-compliance.yml
  title: ''
  type: Attestations
  url: compliance/procurement-sciences-compliance.yml
- group: other
  href: https://artifacts.apis.io/procurement-sciences/eligibility/procurement-sciences-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/procurement-sciences-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/procurement-sciences/ai-preferences/procurement-sciences-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/procurement-sciences-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/procurement-sciences/data-license/procurement-sciences-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/procurement-sciences-data-license.yml
created: '2026-07-17'
description: Procurement Sciences is an AI platform for government contractors that automates the full capture-to-contract lifecycle — opportunity search and bid/no-bid analysis, competitive intelligence and capture planning, compliant proposal generation and AI-assisted drafting, and post-award contract and recompete management — across federal, state, and local markets. The company reports serving 3,000+ businesses, including nearly 50% of the Top 100 government contractors. It was surfaced as a portfolio company of Battery Ventures and added to the API Evangelist network. Procurement Sciences publishes no public developer API surface; this profile is enriched from its public website and its security & compliance (Trust Portal) disclosures — SOC 2 Type II, CMMC Level 2, FedRAMP Moderate, NIST 800-171, and FIPS 140-2.
image: https://cdn.prod.website-files.com/69242d310011dadcfc3c6653/692db9d3d9b5b3e6f011a5bb_og_img.png
layout: provider
modified: '2026-07-20'
name: Procurement Sciences
nav: Providers
network: true
overview: 'Procurement Sciences is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cloud Saas, Artificial Intelligence, Government, and GovTech.


  Procurement Sciences'' developer surface includes documentation, pricing, engineering blog, support, and 15 more developer resources.'
plans:
- name: Procurement Sciences Plans Pricing
  plan_count: 0
  slug: procurement-sciences-plans-pricing
random_paper: 14
score:
  band: emerging
  composite: 20.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.93
      facet: regulatory
      mean: 13.3
      score: 19.5
      weight: 0.15
    base: 19.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.75
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 20.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/procurement-sciences/procurement-sciences-2026-09-02T152109.png
security:
- kind: domain-security
  name: Procurement Sciences Domain Security
  slug: procurement-sciences-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Procurement Sciences Trust Center
  slug: procurement-sciences-trust-center
  summary_line: SOC 2 Type II, CMMC Level 2, FedRAMP Moderate, NIST 800-171, FIPS 140-2
slug: procurement-sciences
tags:
- Company
- Cloud Saas
- Artificial Intelligence
- Government
- GovTech
- GovCon
- Public Sector
- Procurement
- Proposal Automation
- Capture Management
website: https://www.procurementsciences.com/
---
