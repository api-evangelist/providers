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
  title: ''
  type: Compliance
  url: https://www.braincorp.com/trust
- group: agent
  href: https://artifacts.apis.io/braincorporation/llms/braincorporation-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/braincorporation-llms.txt
- group: other
  href: https://artifacts.apis.io/braincorporation/hosts/braincorporation-hosts.yml
  title: ''
  type: Hosts
  url: hosts/braincorporation-hosts.yml
- group: other
  href: https://artifacts.apis.io/braincorporation/vendors/braincorporation-vendors.yml
  title: ''
  type: Vendors
  url: vendors/braincorporation-vendors.yml
- group: build
  href: https://artifacts.apis.io/braincorporation/packages/braincorporation-packages.yml
  title: ''
  type: SDKs
  url: packages/braincorporation-packages.yml
- group: build
  href: https://artifacts.apis.io/braincorporation/packages/braincorporation-packages.yml
  title: ''
  type: Packages
  url: packages/braincorporation-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.braincorp.com/legal/terms-of-use
- group: auth
  title: ''
  type: Security
  url: https://www.braincorp.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.braincorp.com/privacy
- group: other
  title: ''
  type: Leadership
  url: https://www.braincorp.com/team/andy-ng
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/braincorp
- group: auth
  href: https://artifacts.apis.io/braincorporation/security/braincorporation-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/braincorporation-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/braincorporation/security/braincorporation-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/braincorporation-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.braincorp.com
- group: commercial
  href: https://artifacts.apis.io/braincorporation/terms/braincorporation-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/braincorporation-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/braincorporation/privacy/braincorporation-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/braincorporation-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/braincorporation/compliance/braincorporation-compliance.yml
  title: ''
  type: Attestations
  url: compliance/braincorporation-compliance.yml
- group: other
  href: https://artifacts.apis.io/braincorporation/eligibility/braincorporation-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/braincorporation-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/braincorporation/ai-preferences/braincorporation-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/braincorporation-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/braincorporation/data-license/braincorporation-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/braincorporation-data-license.yml
coverage:
  checked: '2026-10-03'
  detail: The website provides no machine‑readable API documentation; attempts to fetch common spec URLs returned HTML or 404.
  evidence:
  - status: 404
    url: https://www.braincorp.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-03'
description: Braincorp (formerly Braincorporation) develops AI‑driven autonomous robotics platforms for enterprises, enabling automated floor‑care, inventory scanning, and fleet management across retail, logistics, and industrial settings. Founded in 2009, the company offers the BrainOS® autonomy platform, ShelfOptix™ scanning‑as‑a‑service, and a suite of AI solutions that integrate with existing infrastructure to improve efficiency, safety, and operational insight.
image: https://cdn.prod.website-files.com/650caff2e60146b72295e1c4/6584c47cb417f2b4cfa8a648_graph-logo.jpg
layout: provider
modified: '2026-10-03'
name: Braincorporation
nav: Providers
network: true
overview: Braincorporation is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Robotics, Autonomous, Enterprise, and Platform.
random_paper: 4
score:
  band: emerging
  composite: 19.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    base: 18.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.41
  coverage:
    artifact_dirs: 15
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
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 14.3
  previous_composite: 19.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/braincorporation/braincorporation-2026-11-03T122432.png
security:
- kind: domain-security
  name: Braincorporation Domain Security
  slug: braincorporation-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Braincorporation Trust Center
  slug: braincorporation-trust-center
  summary_line: SOC 2
slug: braincorporation
tags:
- Artificial Intelligence
- Robotics
- Autonomous
- Enterprise
- Platform
website: https://www.braincorp.com
---
