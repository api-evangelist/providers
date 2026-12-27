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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: design
  href: https://artifacts.apis.io/twinknowledge/conformance/twinknowledge-conformance.yml
  title: ''
  type: Conformance
  url: conformance/twinknowledge-conformance.yml
- group: other
  href: https://artifacts.apis.io/twinknowledge/hosts/twinknowledge-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/twinknowledge-hosts.yml
- group: other
  href: https://artifacts.apis.io/twinknowledge/vendors/twinknowledge-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/twinknowledge-vendors.yml
- group: auth
  href: https://artifacts.apis.io/twinknowledge/security/twinknowledge-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/twinknowledge-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.twinknowledge.com/
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.twinknowledge.com/Trust.dc.html
- group: auth
  title: ''
  type: Security
  url: https://www.twinknowledge.com/Trust-Security.dc.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.twinknowledge.com/Trust-Privacy.dc.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.twinknowledge.com/Trust-Terms-of-Service.dc.html
- group: operate
  title: ''
  type: Contact
  url: https://www.twinknowledge.com/Book-a-Demo.dc.html
created: '2026-12-24'
description: 'TwinKnowledge Inc. (New York, NY) builds an AI knowledge engine for the built environment: its AEC-specific multimodal validation engine reads project drawings, specifications, RFPs and standards, cross-references them against building codes, industry rules and a firm''s own standards, and returns findings cited to their source, covering requirements validation, RFP risk analysis and compliance checks for owners and public-sector agencies, developers, architects and engineers, and contractors. The company reports SOC 2 Type II attestation. No public API, developer portal or API documentation is published on its website.'
image: https://www.twinknowledge.com/assets/favicon-32x32.png
layout: provider
modified: '2026-12-24'
name: TwinKnowledge
nav: Providers
network: true
overview: TwinKnowledge is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Construction, Architecture Engineering and Construction, and Compliance.
plans:
- name: TwinKnowledge Plans Pricing
  plan_count: 0
  slug: twinknowledge-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 0
  name: TwinKnowledge Rate Limits
  slug: twinknowledge-rate-limits
score:
  band: emerging
  composite: 11.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 15.1
      score: 22.8
      weight: 0.15
    base: 10.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.89
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 9.5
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TwinKnowledge Domain Security
  slug: twinknowledge-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: twinknowledge
tags:
- Company
- Artificial Intelligence
- Construction
- Architecture Engineering and Construction
- Compliance
- Requirements Management
- Risk Analysis
- Built Environment
website: https://www.twinknowledge.com/
---
