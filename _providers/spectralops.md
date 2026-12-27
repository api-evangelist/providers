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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 19.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/spectralops/well-known/spectralops-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/spectralops-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/spectralops/plans/spectralops-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/spectralops-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/spectralops/cli/spectralops-cli.yml
  title: ''
  type: CLI
  url: cli/spectralops-cli.yml
- group: other
  href: https://artifacts.apis.io/spectralops/hosts/spectralops-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/spectralops-hosts.yml
- group: build
  href: https://artifacts.apis.io/spectralops/integrations/spectralops-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/spectralops-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/spectralops/vendors/spectralops-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/spectralops-vendors.yml
- group: build
  href: https://artifacts.apis.io/spectralops/packages/spectralops-packages.yml
  title: ''
  type: SDKs
  url: packages/spectralops-packages.yml
- group: build
  href: https://artifacts.apis.io/spectralops/packages/spectralops-packages.yml
  title: ''
  type: Packages
  url: packages/spectralops-packages.yml
- group: auth
  href: https://artifacts.apis.io/spectralops/security/spectralops-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spectralops-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://spectralops.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://spectralops.io/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://get.spectralops.io/signup
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/spectralops
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.checkpoint.com/legal/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://spectralops.io/privacy/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/getspectral
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/spectralops-io/
- group: other
  title: ''
  type: Subprocessors
  url: https://www.checkpoint.com/sub-processors-list/
- group: other
  title: ''
  type: DataResidency
  url: https://spectralops.io/wp-content/uploads/2024/11/23072_CloudGuard-Code-Security_Data_Sheet-1.pdf
- group: other
  title: ''
  type: ExitAssistance
  url: https://spectralops.io/wp-content/uploads/2024/11/23072_CloudGuard-Code-Security_Data_Sheet-1.pdf
created: '2026-12-21'
description: Spectral (SpectralOps) is a developer-first code security platform, acquired by Check Point and now sold as part of Check Point CloudGuard (CloudGuard Code Security). It scans source code, repositories and CI pipelines for exposed secrets, API keys and credentials, infrastructure-as-code misconfigurations and vulnerable dependencies (software composition analysis), using a single self-contained scanner binary that authenticates to the SaaS with a DSN. SpectralOps also publishes open-source security tooling such as keyscope, senv, preflight, netz and service-policy-kit. No public REST API reference was readable from the provider's own hosts in this pass.
image: https://spectralops.io/favicon.ico
layout: provider
modified: '2026-12-24'
name: Spectral
nav: Providers
network: true
overview: 'Spectral is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Code Security, Secrets Detection, DevSecOps, and Software Composition Analysis.


  Spectral''s developer surface includes CLI, pricing, signup flow, and 17 more developer resources.'
plans:
- name: Spectral Plans Pricing
  plan_count: 3
  slug: spectralops-plans-pricing
random_paper: 0
score:
  band: emerging
  composite: 22.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.84
      facet: regulatory
      mean: 15.1
      score: 27.4
      weight: 0.15
    base: 21.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.89
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Spectral Domain Security
  slug: spectralops-domain-security
  summary_line: TLSv1.3 · DMARC
slug: spectralops
tags:
- Company
- Code Security
- Secrets Detection
- DevSecOps
- Software Composition Analysis
- Infrastructure as Code
- CLI
website: https://spectralops.io/
---
