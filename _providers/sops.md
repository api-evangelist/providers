---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The SOPS decrypt Go package provides programmatic access to SOPS-encrypted files from Go applications. It supports decryption of YAML, JSON, ENV, INI, and binary formats using configured key managemen
  name: SOPS Go Library
  slug: sops-go-library
artifact_total: 10
common:
- group: commercial
  href: https://artifacts.apis.io/sops/plans/sops-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sops-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sops/rate-limits/sops-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sops-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sops/finops/sops-finops.yml
  title: ''
  type: FinOps
  url: finops/sops-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/getsops/sops/issues
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/getsops/sops/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/getsops/sops/blob/main/CONTRIBUTING.md
- group: auth
  href: https://artifacts.apis.io/sops/security/sops-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sops-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getsops.io/
- group: docs
  title: ''
  type: Documentation
  url: https://getsops.io/docs/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/getsops
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/getsops/sops
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://github.com/getsops/sops/releases
- group: commercial
  title: ''
  type: License
  url: https://github.com/getsops/sops/blob/main/LICENSE
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/getsops/sops/blob/main/CHANGELOG.rst
- group: start
  title: ''
  type: CNCF Sandbox
  url: https://www.cncf.io/projects/sops/
- group: other
  title: ''
  type: Homebrew
  url: https://formulae.brew.sh/formula/sops
- group: build
  title: ''
  type: Flux Integration
  url: https://fluxcd.io/flux/guides/mozilla-sops/
- group: company
  title: ''
  type: Blog
  url: https://getsops.io/blog/
- group: auth
  title: ''
  type: Security
  url: https://github.com/getsops/sops/blob/main/SECURITY.md
- group: commercial
  href: https://artifacts.apis.io/sops/terms/sops-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sops-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/sops/data-license/sops-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sops-data-license.yml
created: '2025'
description: SOPS (Secrets OPerationS) is a CNCF Sandbox encrypted file editor that supports YAML, JSON, ENV, INI, and binary formats. SOPS encrypts file values while leaving keys in cleartext, enabling secure storage of secrets in version control systems. Supports AWS KMS, GCP KMS, Azure Key Vault, HuaweiCloud KMS, age, and PGP for key management. Originally created at Mozilla and donated to the CNCF in 2023.
examples:
- key_count: 8
  name: SOPS Encrypt File Example
  slug: sops-encrypt-file-example
finops:
- has_sources: false
  method: generated
  name: SOPS Finops
  primary_unit: request
  service_category: API
  slug: sops-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sops.png
json_schemas:
- name: SOPS Encrypted File
  property_count: 1
  slug: sops-encrypted-file
json_structures:
- name: SOPS Config Structure
  property_count: 0
  slug: sops-config-structure
jsonld:
- class_count: 4
  name: Sops Context
  property_count: 11
  slug: sops-context
layout: provider
modified: '2026-05-02'
name: SOPS
nav: Providers
network: true
overview: 'SOPS is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Secrets Management, Encryption, Configuration Management, DevOps, and Security.


  The SOPS catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SOPS''s developer surface includes documentation, release notes, changelog, engineering blog, and 17 more developer resources.'
plans:
- name: SOPS Plans Pricing
  plan_count: 3
  slug: sops-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 5
  name: SOPS Rate Limits
  slug: sops-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: SOPS — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: sops-jsonschema-spectral-rules
score:
  band: emerging
  composite: 22.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    - against: base
      contribution: 4.62
      facet: open_source
      score: 65.0
      weight: 0.1
    base: 18.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.84
  coverage:
    artifact_dirs: 16
    catalog_earned: 54.3
    catalog_earned_first_party: 0.0
    catalog_gap: 60.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 9.8
    contract_quality: 12.7
    developer_ergonomics: 9.3
    discoverability: 66.1
    operational_transparency: 26.2
  open_source:
    applies: true
    score: 65.0
  previous_composite: 22.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sops/sops-2026-06-20T194211.png
security:
- kind: domain-security
  name: SOPS Domain Security
  slug: sops-domain-security
  summary_line: TLSv1.3 · HSTS
slug: sops
tags:
- Secrets Management
- Encryption
- Configuration Management
- DevOps
- Security
- Kubernetes
- CNCF
website: https://getsops.io/
---
