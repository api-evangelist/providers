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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Terra Agentic Access
  operation_count: 1
  slug: terra-bio-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- description: The public API from Terra — 1 operation(s) for public.
  name: Terra Public API
  slug: terra-bio-public-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/terra-bio/agentic-access/terra-bio-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/terra-bio-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/terra-bio/rules/terra-bio-rules.yml
  title: ''
  type: Spectral
  url: rules/terra-bio-rules.yml
- group: auth
  title: ''
  type: Compliance
  url: https://terra.bio/customer-security-requirements/
- group: design
  href: https://artifacts.apis.io/terra-bio/conformance/terra-bio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/terra-bio-conformance.yml
- group: other
  href: https://artifacts.apis.io/terra-bio/hosts/terra-bio-hosts.yml
  title: ''
  type: Hosts
  url: hosts/terra-bio-hosts.yml
- group: other
  href: https://artifacts.apis.io/terra-bio/vendors/terra-bio-vendors.yml
  title: ''
  type: Vendors
  url: vendors/terra-bio-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://terra.bio/register-for-ashg-interactive-workshops/
- group: auth
  href: https://artifacts.apis.io/terra-bio/security/terra-bio-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/terra-bio-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/terra-bio/security/terra-bio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/terra-bio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://terra.bio
- group: docs
  title: ''
  type: Documentation
  url: https://terra.bio/terra-details/
- group: docs
  title: ''
  type: APIReference
  url: https://app.terra.bio/
- group: start
  title: ''
  type: GettingStarted
  url: https://terra.bio/get-started-with-free-cloud-credits/
- group: operate
  title: ''
  type: Support
  url: https://support.terra.bio/hc/en-us/sections/23504885621787
- group: company
  title: ''
  type: Blog
  url: https://terra.bio/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/DataBiosphere/
- group: operate
  title: ''
  type: Roadmap
  url: https://terra.bio/introducing-the-public-terra-roadmap-shaping-the-future-together/
- group: commercial
  title: ''
  type: Pricing
  url: https://terra.bio/terra-plans/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://terra.bio/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://terra.bio/cookie-policy-us/?cmplz_region_redirect=true
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/terra-bio/workspace/terra-bio
- group: commercial
  href: https://artifacts.apis.io/terra-bio/terms/terra-bio-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/terra-bio-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/terra-bio/privacy/terra-bio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/terra-bio-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/terra-bio/compliance/terra-bio-compliance.yml
  title: ''
  type: Attestations
  url: compliance/terra-bio-compliance.yml
- group: other
  href: https://artifacts.apis.io/terra-bio/eligibility/terra-bio-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/terra-bio-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/terra-bio/data-license/terra-bio-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/terra-bio-data-license.yml
created: '2026-10-14'
description: Terra is a leading platform for biomedical data analysis, secure sharing, and global collaboration. It provides researchers with tools to access, analyze, and share petabytes of biomedical data securely, supporting data sovereignty and collaborative science at scale. Terra enables secure data management, extensive computational tools, and a collaborative environment for clinicians and scientists worldwide.
image: https://terra.bio/wp-content/uploads/2023/12/TerraonAzure.png
layout: provider
modified: '2026-10-14'
name: Terra
nav: Providers
network: true
overview: 'Terra publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Public API. Tagged areas include Company, Biomedical, Data Analysis, Collaboration, and Cloud Platform.


  The Terra catalog on APIs.io includes 1 Spectral governance ruleset.


  Terra''s developer surface includes signup flow, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 19 more developer resources.'
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Terra API Rules
  rule_count: 9
  severity_counts:
    error: 7
    hint: 0
    info: 1
    warn: 1
  slug: terra-bio-rules
score:
  band: thin
  composite: 37.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.74
      facet: regulatory
      mean: 15.1
      score: 20.0
      weight: 0.15
    base: 36.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.04
  coverage:
    artifact_dirs: 20
    catalog_earned: 31.5
    catalog_earned_first_party: 0.0
    catalog_gap: 83.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 18.2
    contract_quality: 35.3
    developer_ergonomics: 30.2
    discoverability: 48.2
    operational_transparency: 9.5
  previous_composite: 37.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/terra-bio/terra-bio-2026-11-03T144445.png
security:
- kind: domain-security
  name: Terra Domain Security
  slug: terra-bio-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Terra Trust Center
  slug: terra-bio-trust-center
  summary_line: HIPAA, FedRAMP, GDPR, FIPS 140
slug: terra-bio
tags:
- Company
- Biomedical
- Data Analysis
- Collaboration
- Cloud Platform
website: https://terra.bio
---
