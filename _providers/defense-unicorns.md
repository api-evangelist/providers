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
    cli: quarter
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
  score: 1.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://www.defenseunicorns.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.defenseunicorns.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.defenseunicorns.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.defenseunicorns.com/cli/getting-started/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/defenseunicorns
- group: company
  title: ''
  type: Blog
  url: https://www.defenseunicorns.com/resources/
- group: operate
  title: ''
  type: Support
  url: https://www.defenseunicorns.com/contact/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.defenseunicorns.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.defenseunicorns.com/legal/site-terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.defenseunicorns.com/legal/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/defense-unicorns/security/defense-unicorns-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/defense-unicorns-domain-security.yml
- group: build
  href: https://artifacts.apis.io/defense-unicorns/packages/defense-unicorns-packages.yml
  title: ''
  type: Packages
  url: packages/defense-unicorns-packages.yml
- group: build
  href: https://artifacts.apis.io/defense-unicorns/packages/defense-unicorns-packages.yml
  title: ''
  type: SDKs
  url: packages/defense-unicorns-packages.yml
- group: build
  href: https://artifacts.apis.io/defense-unicorns/cli/defense-unicorns-cli.yml
  title: ''
  type: CLI
  url: cli/defense-unicorns-cli.yml
- group: agent
  href: https://artifacts.apis.io/defense-unicorns/llms/defense-unicorns-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/defense-unicorns-llms.txt
- group: agent
  href: https://artifacts.apis.io/defense-unicorns/well-known/defense-unicorns-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/defense-unicorns-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/defense-unicorns/terms/defense-unicorns-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/defense-unicorns-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/defense-unicorns/privacy/defense-unicorns-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/defense-unicorns-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/defense-unicorns/eligibility/defense-unicorns-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/defense-unicorns-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/defense-unicorns/data-license/defense-unicorns-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/defense-unicorns-data-license.yml
created: '2026-07-17'
description: Defense Unicorns is a defense-technology company that makes running modern software on military systems easy — from cloud to edge, satellites to submarines. Its UDS (Unicorn Delivery Service) platform is a secure-by-default, airgap-native software delivery stack built on Kubernetes and Zarf, bundling Istio, Keycloak, Authservice, Prometheus/Grafana, Vector/Loki, Falco and the Pepr policy engine. The company ships its developer surface as open-source CLIs and libraries — the UDS CLI, Pepr, Lula (compliance-as-code / OSCAL), and the Maru task runner — rather than a hosted REST API. Offerings span UDS Core, UDS Fleet, UDS Enterprise, software factories, compliance automation, and forward-deployed engineering. Backed by Sapphire Ventures.
image: https://avatars.githubusercontent.com/u/87975021?v=4
layout: provider
modified: '2026-07-18'
name: Defense Unicorns
nav: Providers
network: true
overview: 'Defense Unicorns is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Infrastructure, DevSecOps, Kubernetes, and Defense.


  Defense Unicorns'' developer surface includes documentation, getting-started guide, engineering blog, support, pricing, CLI, and 14 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 21.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 22.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.54
  coverage:
    artifact_dirs: 14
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
    developer_ergonomics: 41.9
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 21.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/defense-unicorns/defense-unicorns-2026-07-25T211616.png
security:
- kind: domain-security
  name: Defense Unicorns Domain Security
  slug: defense-unicorns-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: defense-unicorns
tags:
- Company
- Infrastructure
- DevSecOps
- Kubernetes
- Defense
- Software Delivery
- Compliance
- Open Source
- Air Gap
website: https://www.defenseunicorns.com/
---
