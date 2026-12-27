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
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.3
  scored_at: '2026-12-26'
api_count: 6
apis:
- description: Cloud Custodian provides rules-engine capabilities for managing cloud resources with security, compliance, and cost optimization policies.
  name: Cloud Custodian
  slug: cloud-custodian
- description: 'The Cloud Custodian AWS provider enables policy-as-code management of Amazon Web Services resources including EC2, S3, IAM, RDS, Lambda, and hundreds of other AWS service resource types. Policies can '
  name: Cloud Custodian AWS Provider
  slug: cloud-custodian-aws
- description: The Cloud Custodian Azure provider enables policy-as-code management of Microsoft Azure resources including virtual machines, storage accounts, network security groups, and other Azure services. Polic
  name: Cloud Custodian Azure Provider
  slug: cloud-custodian-azure
- description: The Cloud Custodian GCP provider enables policy-as-code management of Google Cloud Platform resources including Compute Engine instances, GCS buckets, Cloud SQL instances, and other GCP services. Poli
  name: Cloud Custodian GCP Provider
  slug: cloud-custodian-gcp
- description: 'c7n-org is a Cloud Custodian tool for running policies across multiple cloud accounts, projects, or subscriptions in parallel. It uses an accounts configuration file with assumed roles to orchestrate '
  name: Cloud Custodian C7n-Org
  slug: cloud-custodian-c7n-org
- description: c7n-mailer is a Cloud Custodian notification tool that subscribes to an SQS queue populated by policy actions and sends notifications via SES email, Slack messages, or integrations with DataDog and Sp
  name: Cloud Custodian C7n-Mailer
  slug: cloud-custodian-c7n-mailer
artifact_total: 15
asyncapis:
- description: The Cloud Custodian c7n-mailer AsyncAPI defines the event-driven notification interface used by the Cloud Custodian policy engine to deliver policy violation alerts. When a policy's notify action fire
  name: Cloud Custodian c7n-mailer Notification Events
  slug: cloud-custodian-mailer-asyncapi
common:
- group: commercial
  href: https://artifacts.apis.io/cloud-custodian/plans/cloud-custodian-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cloud-custodian-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cloud-custodian/rate-limits/cloud-custodian-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cloud-custodian-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cloud-custodian/finops/cloud-custodian-finops.yml
  title: ''
  type: FinOps
  url: finops/cloud-custodian-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/cloud-custodian/cloud-custodian/issues
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/cloud-custodian/cloud-custodian/blob/main/SECURITY.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/cloud-custodian/cloud-custodian/blob/main/LICENSE
- group: auth
  href: https://artifacts.apis.io/cloud-custodian/security/cloud-custodian-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cloud-custodian-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cloudcustodian.io/
- group: docs
  title: ''
  type: Documentation
  url: https://cloudcustodian.io/docs/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cloud-custodian/cloud-custodian
- group: start
  title: ''
  type: GettingStarted
  url: https://cloudcustodian.io/docs/quickstart/index.html
- group: operate
  title: ''
  type: Community
  url: https://cloudcustodian.io/community/
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/cloud-custodian/cloud-custodian
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/cloud-custodian/cloud-custodian/releases
- group: design
  href: https://artifacts.apis.io/cloud-custodian/json-ld/cloud-custodian-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/cloud-custodian-context.jsonld
- group: docs
  href: https://artifacts.apis.io/cloud-custodian/json-schema/cloud-custodian-policy-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/cloud-custodian-policy-schema.json
- group: docs
  href: https://artifacts.apis.io/cloud-custodian/asyncapi/cloud-custodian-mailer-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/cloud-custodian-mailer-asyncapi.yml
- group: commercial
  href: https://artifacts.apis.io/cloud-custodian/terms/cloud-custodian-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cloud-custodian-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/cloud-custodian/data-license/cloud-custodian-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cloud-custodian-data-license.yml
created: '2025-01-01'
description: Cloud Custodian is an open-source rules engine for cloud security, compliance, and cost-optimization governance now stewarded by Stacklet. Operators express policies as YAML files that select a cloud resource type, apply filters, and execute actions; the engine then runs those policies against AWS, Azure, and GCP via provider-specific plugins. Custodian does not expose a developer REST API of its own - integration is via the c7n CLI, the policy YAML schema, c7n-org for multi-account fan-out, and c7n-mailer for SQS-driven notifications.
finops:
- has_sources: false
  method: generated
  name: Cloud Custodian Finops
  primary_unit: request
  service_category: API
  slug: cloud-custodian-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cloud-custodian.png
json_schemas:
- name: Cloud Custodian Policy File
  property_count: 2
  slug: cloud-custodian-policy
jsonld:
- class_count: 0
  name: Cloud Custodian Context
  property_count: 8
  slug: cloud-custodian-context
layout: provider
modified: '2026-04-27'
name: Cloud Custodian
nav: Providers
network: true
overview: 'Cloud Custodian is listed with 6 APIs on the [APIs.io](https://apis.io/) network, including C7n-Mailer, and 5 more. Tagged areas include Cloud Security, Compliance, Cost Optimization, Multi-Cloud, and Policy as Code.


  The Cloud Custodian catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Cloud Custodian''s developer surface includes documentation, getting-started guide, changelog, and 16 more developer resources.'
plans:
- name: Cloud Custodian Plans Pricing
  plan_count: 3
  slug: cloud-custodian-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 5
  name: Cloud Custodian Rate Limits
  slug: cloud-custodian-rate-limits
rules:
- authorship: generated
  effective_rule_count: 30
  extends:
  - spectral:asyncapi
  name: Cloud Custodian — asyncapi rules
  rule_count: 3
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 2
  slug: cloud-custodian-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Cloud Custodian — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: cloud-custodian-jsonschema-spectral-rules
score:
  band: thin
  composite: 36.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.74
      facet: regulatory
      mean: 15.1
      score: 10.2
      weight: 0.15
    - against: base
      contribution: 2.55
      facet: open_source
      score: 60.0
      weight: 0.1
    base: 34.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.3
  coverage:
    artifact_dirs: 14
    catalog_earned: 55.9
    catalog_earned_first_party: 0.0
    catalog_gap: 59.1
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 13.6
    contract_quality: 51.5
    developer_ergonomics: 32.6
    discoverability: 62.5
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 60.0
  previous_composite: 36.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cloud-custodian/cloud-custodian-2026-06-20T174534.png
security:
- kind: domain-security
  name: Cloud Custodian Domain Security
  slug: cloud-custodian-domain-security
  summary_line: TLSv1.3
slug: cloud-custodian
tags:
- Cloud Security
- Compliance
- Cost Optimization
- Multi-Cloud
- Policy as Code
website: https://cloudcustodian.io/
---
