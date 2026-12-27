---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
asyncapis:
- description: ''
  name: Kubeark Webhooks
  slug: kubeark-webhooks
common:
- group: auth
  href: https://artifacts.apis.io/kubeark/security/kubeark-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kubeark-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kubeark.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.kubeark.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.kubeark.com/getting-started
- group: company
  title: ''
  type: Blog
  url: https://kubeark.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://kubeark.com/contact-us/
- group: operate
  title: Support Policy
  type: Support
  url: https://kubeark.com/support-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kubeark.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kubeark.com/wp-content/uploads/2025/01/2023.02.10.kubeark-privacy-statement.pdf
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Kubeark
- group: other
  title: ''
  type: CaseStudies
  url: https://kubeark.com/success-stories/
- group: operate
  title: Release Notes
  type: ChangeLog
  url: https://docs.kubeark.com/release-notes
- group: operate
  href: https://artifacts.apis.io/kubeark/changelog/kubeark-changelog.yml
  title: Change Log Artifact
  type: ChangeLog
  url: changelog/kubeark-changelog.yml
- group: design
  href: https://artifacts.apis.io/kubeark/lifecycle/kubeark-lifecycle.yml
  title: Product Lifecycle Artifact
  type: Lifecycle
  url: lifecycle/kubeark-lifecycle.yml
- group: operate
  title: Product Lifecycle and Support Policy
  type: Deprecation
  url: https://docs.kubeark.com/product-lifecycle
- group: auth
  href: https://artifacts.apis.io/kubeark/authentication/kubeark-authentication.yml
  title: Authentication Profile
  type: Authentication
  url: authentication/kubeark-authentication.yml
- group: design
  href: https://artifacts.apis.io/kubeark/conformance/kubeark-conformance.yml
  title: Standards Conformance
  type: Conformance
  url: conformance/kubeark-conformance.yml
- group: design
  href: https://artifacts.apis.io/kubeark/conventions/kubeark-conventions.yml
  title: Platform Conventions
  type: Conventions
  url: conventions/kubeark-conventions.yml
- group: design
  href: https://artifacts.apis.io/kubeark/asyncapi/kubeark-webhooks.yml
  title: Webhook and Trigger Catalog
  type: Webhooks
  url: asyncapi/kubeark-webhooks.yml
- group: design
  href: https://artifacts.apis.io/kubeark/data-model/kubeark-data-model.yml
  title: Entity Model
  type: DataModel
  url: data-model/kubeark-data-model.yml
- group: auth
  href: https://artifacts.apis.io/kubeark/security/kubeark-domain-security.yml
  title: Domain Security Probe
  type: DomainSecurity
  url: security/kubeark-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/kubeark/llms/kubeark-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kubeark-llms.txt
- group: other
  href: https://artifacts.apis.io/kubeark/privacy/kubeark-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kubeark-privacy-policy.yml
created: '2026-07-17'
description: 'Kubeark is an enterprise orchestration and AI automation platform that standardizes system integration across hybrid estates. It combines three surfaces: workflow automation, where technical teams and end users build language-agnostic workflows and long-running jobs from a node-based editor; integration, which connects existing systems, SaaS applications, databases and internal APIs through prebuilt connectors and actions; and agentic automation, which deploys autonomous AI agents that can run on-premise for compliance-sensitive environments. The platform operates on two perspectives, a Kubernetes perspective covering clusters, templates and deployments, and a Terraform-centric infrastructure perspective for provisioning. Kubeark bundles its own identity provider, Kubeark Identity, supporting SAML2, LDAP, OAuth2, OIDC and SCIM, plus local and global vaults for secrets. It ships as self-hosted, cloud, hybrid or on-premises software licensed by number of templates and clusters,
  and publishes no public API, OpenAPI description or SDKs.'
image: https://kubeark.com/wp-content/uploads/2025/01/cropped-kubeark-flaticon-270x270.png
layout: provider
modified: '2026-07-19'
name: Kubeark
nav: Providers
network: true
overview: 'Kubeark is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Orchestration, Automation, Workflow Automation, and Integration.


  The Kubeark catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Kubeark''s developer surface includes documentation, getting-started guide, engineering blog, support, changelog, authentication, and 17 more developer resources.'
random_paper: 21
score:
  band: thin
  composite: 32.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 15.1
      score: 16.1
      weight: 0.15
    base: 32.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.33
  coverage:
    artifact_dirs: 16
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 18.2
    contract_quality: 44.2
    developer_ergonomics: 32.6
    discoverability: 55.4
    operational_transparency: 33.3
  previous_composite: 32.3
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kubeark/kubeark-2026-07-25T224325.png
security:
- kind: authentication
  name: Kubeark Authentication
  slug: kubeark-authentication
  summary_line: openIdConnect/oauth2/saml2/ldap/apiKey · 0 schemes
- kind: domain-security
  name: Kubeark Domain Security
  slug: kubeark-domain-security
  summary_line: TLSv1.3 · DMARC
slug: kubeark
tags:
- Company
- Orchestration
- Automation
- Workflow Automation
- Integration
- Kubernetes
- Infrastructure as Code
- Terraform
- AI Agents
- DevOps
- Self-Hosted
website: https://kubeark.com/
---
