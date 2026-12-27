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
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/arintra/conformance/arintra-conformance.yml
  title: ''
  type: Conformance
  url: conformance/arintra-conformance.yml
- group: agent
  href: https://artifacts.apis.io/arintra/llms/arintra-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/arintra-llms.txt
- group: other
  href: https://artifacts.apis.io/arintra/hosts/arintra-hosts.yml
  title: ''
  type: Hosts
  url: hosts/arintra-hosts.yml
- group: build
  href: https://artifacts.apis.io/arintra/integrations/arintra-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/arintra-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/arintra/vendors/arintra-vendors.yml
  title: ''
  type: Vendors
  url: vendors/arintra-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://dev.arintra.com/
- group: auth
  href: https://artifacts.apis.io/arintra/security/arintra-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arintra-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.arintra.com/
- group: company
  title: ''
  type: Blog
  url: https://www.arintra.com/resources/blogs
- group: operate
  title: ''
  type: Support
  url: https://www.arintra.com/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.arintra.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.arintra.com/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/arintra/
created: '2026-12-09'
description: Arintra is a healthcare revenue-cycle AI company (Y Combinator backed) that offers an agentic, enterprise-grade platform for autonomous medical coding, clinical documentation intelligence, and denial intelligence and appeals. The platform integrates with EHRs such as Epic and athenahealth (listed in the Epic Showroom and athenahealth Marketplace) and serves health systems and provider groups across care settings and specialties. Arintra publishes no public developer API documentation.
image: https://cdn.prod.website-files.com/654b2d530601810c247fdd5d/6a85db45016912f2f5850d16_meta2.png
layout: provider
modified: '2026-12-09'
name: Arintra
nav: Providers
network: true
overview: 'Arintra is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Medical Coding, Revenue Cycle Management, and Artificial Intelligence.


  Arintra''s developer surface includes documentation, engineering blog, support, and 10 more developer resources.'
plans:
- name: Arintra Plans Pricing
  plan_count: 0
  slug: arintra-plans-pricing
random_paper: 33
score:
  band: emerging
  composite: 14.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.03
      facet: regulatory
      mean: 12.1
      score: 12.3
      weight: 0.15
    base: 14.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.41
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 12.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Arintra Domain Security
  slug: arintra-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: arintra
tags:
- Company
- Healthcare
- Medical Coding
- Revenue Cycle Management
- Artificial Intelligence
- Clinical Documentation
website: https://www.arintra.com/
---
