---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 64
  human_in_the_loop: 1
  name: Rainforest QA Agentic Access
  operation_count: 113
  slug: rainforest-qa-agentic-access
  summary_line: 113 operations · 64 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://app.rainforestqa.com/api
  baseurl_source: declared
  description: Operations about callbacks
  name: Rainforest QA Callback API
  phrasing_intents:
  - id: post-callback
    intent: Notify Rainforest that a run callback is done
    question: How do I tell Rainforest a before_run webhook callback finished?
  phrasing_ops: 1
  slug: rainforest-qa-callback-api
- baseURL: https://app.rainforestqa.com/api
  baseurl_source: declared
  description: Operations about clients
  name: Rainforest QA Clients API
  phrasing_intents:
  - id: get-clients
    intent: Get my account details
    question: What are my account details in Rainforest QA?
  - id: put-clients
    intent: Update my account settings
    question: How do I change my account's default execution method?
  - id: get-client-stats
    intent: Get my usage stats
    question: How much have I used this month?
  - id: post-clients-select
    intent: Switch to a different client
    question: How do I switch my API calls to a different client?
  phrasing_ops: 4
  slug: rainforest-qa-clients-api
- baseURL: https://app.rainforestqa.com/api
  baseurl_source: declared
  description: Operations about connections
  name: Rainforest QA Connections API
  phrasing_intents:
  - id: get-connections
    intent: List connections
    question: Which connections have I set up in Rainforest QA?
  - id: create-connection
    intent: Create a connection
    question: How do I create a new connection?
  - id: get-connection
    intent: Get a connection
    question: What are the details of one connection?
  - id: rename-connection
    intent: Rename a connection
    question: Can I rename an existing connection?
  - id: delete-connection
    intent: Delete a connection
    question: How do I delete a connection?
  - id: get-connection-status
    intent: Check a connection's status
    question: Is my connection active?
  - id: regenerate-api-token
    intent: Regenerate a connection's API token
    question: How do I rotate a connection's API token?
  phrasing_ops: 7
  slug: rainforest-qa-connections-api
- baseURL: https://app.rainforestqa.com/api
  baseurl_source: declared
  description: Operations about credit_cards
  name: Rainforest QA Credit Cards API
  phrasing_intents:
  - id: get-credit_cards
    intent: List saved credit cards
    question: Which credit cards are saved on my account?
  phrasing_ops: 1
  slug: rainforest-qa-credit-cards-api
- baseURL: https://app.rainforestqa.com/api
  baseurl_source: declared
  description: Operations about environments
  name: Rainforest QA Environments API
  phrasing_intents:
  - id: get-environments
    intent: List environments
    question: What environments are set up in Rainforest QA?
  - id: post-environments
    intent: Create an environment
    question: How do I add a new environment and site-environments for each site?
  - id: get-environment
    intent: Get an environment
    question: What URL and webhook does a given environment use?
  - id: put-environment
    intent: Update an environment
    question: How do I change the default webhook on an existing environment?
  - id: delete-environment
    intent: Delete an environment
    question: How do I delete an environment and its site-environments?
  phrasing_ops: 5
  slug: rainforest-qa-environments-api
- baseURL: https://app.rainforestqa.com/api
  baseurl_source: declared
  description: Operations about features
  name: Rainforest QA Features API
  phrasing_intents:
  - id: get-features
    intent: List features
    question: What features are in my Rainforest project?
  - id: post-features
    intent: Create a feature
    question: How do I add a new feature to a project?
  - id: get-feature
    intent: Get a feature
    question: How do I look up one feature by id?
  - id: put-feature
    intent: Rename a feature
    question: How do I rename an existing feature?
  - id: delete-feature
    intent: Delete a feature
    question: How do I delete a feature?
  - id: post-feature-tests
    intent: Add tests to a feature
    question: How do I attach existing tests to a feature?
  - id: delete-feature-tests
    intent: Remove tests from a feature
    question: How do I detach tests from a feature?
  phrasing_ops: 7
  slug: rainforest-qa-features-api
- baseURL: https://app.rainforestqa.com/api
  baseurl_source: declared
  description: Operations about folders
  name: Rainforest QA Folders API
  phrasing_intents:
  - id: get-folders
    intent: List folders
    question: How do I list all folders in Rainforest QA?
  - id: post-folders
    intent: Create a folder
    question: How do I create a new folder to organize my tests?
  - id: get-folder
    intent: Get a folder and its tests
    question: How do I see the tests inside a folder?
  - id: put-folder
    intent: Update a folder
    question: How do I rename a folder or change its filters?
  - id: delete-folder
    intent: Delete a folder
    question: How do I delete a folder I no longer need?
  phrasing_ops: 5
  slug: rainforest-qa-folders-api
- baseURL: https://app.rainforestqa.com/api
  baseurl_source: declared
  description: Operations about generators
  name: Rainforest QA Generators API
  phrasing_intents:
  - id: get-generators
    intent: List data generators
    question: What data generators are available for test data?
  - id: post-generators
    intent: Create a data generator
    question: How do I create a reusable tabular generator for test data?
  - id: get-generator
    intent: Get a test generator
    question: How do I look up one test generator by id?
  - id: put-generator
    intent: Update a data generator
    question: How do I change the description of an existing generator?
  - id: delete-generator
    intent: Delete a test generator
    question: How do I delete a test generator?
  - id: get-generator-rows
    intent: List rows of a generator
    question: What rows does a generator contain?
  - id: post-generator-rows
    intent: Add a row to a generator
    question: How do I add one row of test data to a generator?
  - id: post-generator-rows-batch
    intent: Add many rows to a generator
    question: How do I bulk load rows into a generator?
  phrasing_ops: 11
  slug: rainforest-qa-generators-api
- baseURL: https://app.rainforestqa.com/api
  baseurl_source: declared
  description: Operations about on_premise_crowds
  name: Rainforest QA On Premise Crowd API
  phrasing_intents:
  - id: get-on_premise_crowd_testers
    intent: List on-premises crowd testers
    question: Which testers are registered on our on-premises crowd?
  - id: post-on_premise_crowd_testers
    intent: Add an on-premises crowd tester
    question: How do I add a tester to our on-premises crowd?
  - id: delete-on_premise_crowd_tester
    intent: Remove an on-premises crowd tester
    question: How do I remove a tester from our on-premises crowd?
  phrasing_ops: 3
  slug: rainforest-qa-on-premise-crowd-api
- baseURL: https://app.rainforestqa.com/api
  baseurl_source: declared
  description: Operations about run_groups
  name: Rainforest QA Run Groups API
  phrasing_intents:
  - id: get-run_groups
    intent: List test run groups
    question: Which run groups have I set up for my test runs?
  - id: post-run_groups
    intent: Create a run group
    question: How do I create a new group of tests to run together?
  - id: post-run_group-elements-batch
    intent: Add many elements to a run group
    question: Can I add several tests or features to a run group in one request?
  - id: delete-run_group-elements-batch
    intent: Remove several elements from a run group
    question: How do I remove a batch of elements from a run group at once?
  - id: get-run_group
    intent: Get a run group
    question: What crowd and environment does a particular run group use?
  - id: put-run_group
    intent: Update a run group
    question: How do I change the crowd or environment on an existing run group?
  - id: delete-run_group
    intent: Delete a run group
    question: How do I delete a run group I no longer need?
  - id: get-run_group-runs
    intent: List runs of a run group
    question: Which test runs have been run against a run group?
  phrasing_ops: 13
  slug: rainforest-qa-run-groups-api
- baseURL: https://app.rainforestqa.com/api
  baseurl_source: declared
  description: Operations about runs
  name: Rainforest QA Runs API
  phrasing_intents:
  - id: post-runs
    intent: Run a batch of tests
    question: How do I run a whole set of tests against a site?
  - id: get-runs
    intent: List test runs
    question: Which test runs have been run against a particular environment?
  - id: get-run-test
    intent: Get one test result from a run
    question: What was the outcome of a specific test in a run?
  - id: get-runs-historical_usage
    intent: Get historical test run credit usage
    question: How many test credits have I used over time?
  - id: get-run
    intent: Get a test run
    question: What is the status and result of a completed test run?
  - id: put-run
    intent: Update a test run
    question: How do I change the release information on a test run?
  - id: delete-run
    intent: Cancel a test run
    question: How do I cancel a test run that is still in progress?
  - id: get-run-junit
    intent: Download a run's JUnit XML
    question: Where can I get the JUnit XML report for a test run?
  phrasing_ops: 15
  slug: rainforest-qa-runs-api
- baseURL: https://app.rainforestqa.com/api
  baseurl_source: declared
  description: Operations about site_environments
  name: Rainforest QA Site Environments API
  phrasing_intents:
  - id: get-site_environments
    intent: List sites and their environments
    question: Which sites and environments do I have access to?
  - id: put-site-environment
    intent: Update a site environment's URL
    question: How do I change the URL of a site in an environment?
  phrasing_ops: 2
  slug: rainforest-qa-site-environments-api
- baseURL: https://app.rainforestqa.com/api
  baseurl_source: declared
  description: Operations about sites
  name: Rainforest QA Sites API
  phrasing_intents:
  - id: put-site
    intent: Update a site
    question: How do I rename a site?
  - id: get-site
    intent: Get a site
    question: What are the details of one site?
  - id: delete-site
    intent: Delete a site and its environments
    question: How do I delete a site and all its environments?
  - id: get-sites
    intent: List sites
    question: Which sites do I have?
  - id: post-sites
    intent: Create a site with its environments
    question: How do I create a new site?
  phrasing_ops: 5
  slug: rainforest-qa-sites-api
- baseURL: https://app.rainforestqa.com/api
  baseurl_source: declared
  description: Operations about tags
  name: Rainforest QA Tags API
  phrasing_intents:
  - id: get-tags
    intent: List test tags
    question: What tags are defined for my tests?
  - id: put-tag
    intent: Rename a test tag
    question: How do I rename a tag that's used on tests?
  - id: delete-tag
    intent: Delete a test tag
    question: How do I remove a tag from all my tests?
  phrasing_ops: 3
  slug: rainforest-qa-tags-api
- baseURL: https://app.rainforestqa.com/api
  baseurl_source: declared
  description: Operations about test_results
  name: Rainforest QA Test Results API
  phrasing_intents:
  - id: get-test_results
    intent: List test results
    question: Which test results failed in a particular release?
  phrasing_ops: 1
  slug: rainforest-qa-test-results-api
- baseURL: https://app.rainforestqa.com/api
  baseurl_source: declared
  description: Operations about tests
  name: Rainforest QA Tests API
  phrasing_intents:
  - id: get-test-version
    intent: Get a test version
    question: How do I see the steps of an older version of a test?
  - id: get-tests
    intent: List tests
    question: Which tests are failing in a particular run group?
  - id: post-tests
    intent: Create a test
    question: How do I create a new test from a prompt?
  - id: put-tests
    intent: Update many tests at once
    question: Can I change the priority of every test in a run group?
  - id: delete-tests
    intent: Delete many tests at once
    question: Can I delete all tests in a run group in one call?
  - id: post-tests-duplicate
    intent: Duplicate many tests
    question: Can I copy a whole run group of tests?
  - id: put-test-regenerate
    intent: Regenerate a test from a prompt
    question: Can I rewrite a test with AI from a new prompt?
  - id: post-tests-tags
    intent: Tag a group of tests
    question: Can I add tags to a batch of tests?
  phrasing_ops: 19
  slug: rainforest-qa-tests-api
- baseURL: https://app.rainforestqa.com/api
  baseurl_source: declared
  description: Operations about users
  name: Rainforest QA Users API
  phrasing_intents:
  - id: get-users
    intent: List users in the account
    question: Who are the users in my Rainforest account?
  - id: post-users
    intent: Invite a user to the account
    question: How do I invite a new person to my account?
  - id: get-users-all
    intent: List all users with and without permissions
    question: Can I get every user, including those without permissions?
  - id: put-users-permissions
    intent: Update user permissions
    question: How do I change who has access to what?
  - id: post-users-reset_password
    intent: Reset a user's password
    question: How do I send a password reset to a user?
  - id: get-user
    intent: Get a user's account information
    question: What account details are stored for a user?
  - id: put-user
    intent: Update a user's details
    question: How do I change a user's name or email?
  - id: delete-user
    intent: Delete a user account
    question: How do I remove a user from the account?
  phrasing_ops: 10
  slug: rainforest-qa-users-api
- baseURL: https://app.rainforestqa.com/api
  baseurl_source: declared
  conformant_ops: 0
  description: Operations about vm_stacks
  name: Rainforest QA Vm Stack API
  phrasing_intents:
  - id: get-vm_stack
    intent: List IP addresses testers use
    question: Which IP addresses do Rainforest testers connect from?
  phrasing_ops: 1
  slug: rainforest-qa-vm-stack-api
artifact_total: 46
asyncapis:
- description: ''
  name: Rainforest Qa Webhooks
  slug: rainforest-qa-webhooks
collections:
- collection_type: open
  name: Rainforest callback API
  slug: open-rainforest-qa-callback-api
- collection_type: open
  name: Rainforest callback clients API
  slug: open-rainforest-qa-clients-api
- collection_type: open
  name: Rainforest callback connections API
  slug: open-rainforest-qa-connections-api
- collection_type: open
  name: Rainforest callback credit_cards API
  slug: open-rainforest-qa-credit-cards-api
- collection_type: open
  name: Rainforest callback environments API
  slug: open-rainforest-qa-environments-api
- collection_type: open
  name: Rainforest callback features API
  slug: open-rainforest-qa-features-api
- collection_type: open
  name: Rainforest callback folders API
  slug: open-rainforest-qa-folders-api
- collection_type: open
  name: Rainforest callback generators API
  slug: open-rainforest-qa-generators-api
- collection_type: open
  name: Rainforest callback on_premise_crowd API
  slug: open-rainforest-qa-on-premise-crowd-api
- collection_type: open
  name: Rainforest callback run_groups API
  slug: open-rainforest-qa-run-groups-api
- collection_type: open
  name: Rainforest callback runs API
  slug: open-rainforest-qa-runs-api
- collection_type: open
  name: Rainforest callback site_environments API
  slug: open-rainforest-qa-site-environments-api
- collection_type: open
  name: Rainforest callback sites API
  slug: open-rainforest-qa-sites-api
- collection_type: open
  name: Rainforest callback tags API
  slug: open-rainforest-qa-tags-api
- collection_type: open
  name: Rainforest callback test_results API
  slug: open-rainforest-qa-test-results-api
- collection_type: open
  name: Rainforest callback tests API
  slug: open-rainforest-qa-tests-api
- collection_type: open
  name: Rainforest callback users API
  slug: open-rainforest-qa-users-api
- collection_type: open
  name: Rainforest callback vm_stack API
  slug: open-rainforest-qa-vm-stack-api
common:
- group: commercial
  href: https://artifacts.apis.io/rainforest-qa/plans/rainforest-qa-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rainforest-qa-plans-pricing.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/rainforest-qa/overview
- group: other
  href: https://artifacts.apis.io/rainforest-qa/capabilities/rainforest-qa-capability-edges.yml
  title: Rainforest QA Business Capability Map
  type: CapabilityMap
  url: capabilities/rainforest-qa-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/rainforest-qa/overlays/rainforest-qa-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/rainforest-qa-openapi-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.rainforestqa.com/
- group: docs
  title: ''
  type: Documentation
  url: https://help.rainforestqa.com/
- group: docs
  title: ''
  type: APIReference
  url: https://help.rainforestqa.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://help.rainforestqa.com/docs/the-rainforest-api
- group: operate
  title: ''
  type: Support
  url: https://help.rainforestqa.com/
- group: company
  title: ''
  type: Blog
  url: https://www.rainforestqa.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rainforestapp
- group: commercial
  title: ''
  type: Pricing
  url: https://www.rainforestqa.com/pricing
- group: start
  title: ''
  type: Login
  url: https://app.rainforestqa.com/auth/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rainforestqa.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rainforestqa.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.rainforestqa.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://changelog.rainforestqa.com/
- group: build
  href: https://artifacts.apis.io/rainforest-qa/cli/rainforest-qa-cli.yml
  title: ''
  type: CLI
  url: cli/rainforest-qa-cli.yml
- group: build
  href: https://artifacts.apis.io/rainforest-qa/packages/rainforest-qa-packages.yml
  title: ''
  type: Packages
  url: packages/rainforest-qa-packages.yml
- group: build
  href: https://artifacts.apis.io/rainforest-qa/packages/rainforest-qa-packages.yml
  title: ''
  type: SDKs
  url: packages/rainforest-qa-packages.yml
- group: agent
  href: https://artifacts.apis.io/rainforest-qa/mcp/rainforest-qa-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/rainforest-qa-mcp.yml
- group: agent
  href: https://artifacts.apis.io/rainforest-qa/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/rainforest-qa/asyncapi/rainforest-qa-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/rainforest-qa-webhooks.yml
- group: design
  href: https://artifacts.apis.io/rainforest-qa/lifecycle/rainforest-qa-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/rainforest-qa-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/rainforest-qa/changelog/rainforest-qa-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/rainforest-qa-changelog.yml
- group: design
  href: https://artifacts.apis.io/rainforest-qa/conformance/rainforest-qa-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rainforest-qa-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.rainforestqa.com/security
- group: agent
  href: https://artifacts.apis.io/rainforest-qa/llms/rainforest-qa-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rainforest-qa-llms.txt
- group: agent
  href: https://artifacts.apis.io/rainforest-qa/well-known/rainforest-qa-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rainforest-qa-well-known.yml
- group: agent
  href: https://artifacts.apis.io/rainforest-qa/agentic-access/rainforest-qa-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rainforest-qa-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/rainforest-qa/security/rainforest-qa-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/rainforest-qa-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/rainforest-qa/security/rainforest-qa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rainforest-qa-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/rainforest-qa/authentication/rainforest-qa-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rainforest-qa-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.rainforestqa.com/
- group: commercial
  href: https://artifacts.apis.io/rainforest-qa/terms/rainforest-qa-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rainforest-qa-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rainforest-qa/privacy/rainforest-qa-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rainforest-qa-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/rainforest-qa/compliance/rainforest-qa-compliance.yml
  title: ''
  type: Attestations
  url: compliance/rainforest-qa-compliance.yml
- group: other
  href: https://artifacts.apis.io/rainforest-qa/eligibility/rainforest-qa-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/rainforest-qa-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/rainforest-qa/data-license/rainforest-qa-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/rainforest-qa-data-license.yml
created: '2026-07-17'
description: Rainforest QA is a no-code software testing platform that combines AI-powered test creation, crowdsourced manual QA, and automated browser testing in one place. Its REST API and command-line interface let teams create and manage tests, environments, sites and folders, trigger and rerun test runs, and pull JUnit results directly from CI/CD pipelines. Run-lifecycle webhooks (initializing_run, before_run, after_run) with HMAC-signed callbacks support advanced deploy-gated integrations. Authentication is via a CLIENT_TOKEN API key header.
finops:
- has_sources: true
  method: derived
  name: Rainforest QA Finops
  primary_unit: ''
  service_category: ''
  slug: rainforest-qa-finops
  template: true
image: https://files.readme.io/b4c4a73843894a94128b97dfacf7cd0936025ad438ac2bcff381bdfcae2125ec-VariationPrimary_AspectFull_ColorWhite2x.png
layout: provider
modified: '2026-07-20'
name: Rainforest QA
nav: Providers
network: true
overview: 'Rainforest QA publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Callback API, Clients API, Connections API, and 15 more. Tagged areas include Testing, QA, Test Automation, Software Testing, and CI/CD.


  The Rainforest QA catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Rainforest QA''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, changelog, and 32 more developer resources.'
plans:
- name: Rainforest QA Plans Pricing
  plan_count: 0
  slug: rainforest-qa-plans-pricing
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Rainforest QA API Rules
  rule_count: 54
  severity_counts:
    error: 46
    hint: 0
    info: 2
    warn: 6
  slug: rainforest-qa-rules
score:
  band: strong
  composite: 55.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.74
      facet: regulatory
      mean: 15.1
      score: 26.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.78
  coverage:
    artifact_dirs: 39
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 18.2
    contract_quality: 55.5
    developer_ergonomics: 64.5
    discoverability: 73.2
    operational_transparency: 40.5
  previous_composite: 55.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 18
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/rainforest-qa/rainforest-qa-2026-08-17T124920.png
security:
- kind: authentication
  name: Rainforest QA Authentication
  slug: rainforest-qa-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Rainforest QA Domain Security
  slug: rainforest-qa-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Rainforest QA Trust Center
  slug: rainforest-qa-trust-center
  summary_line: SOC 2, HIPAA
skill_count: 2
skills:
- name: Manage Rainforest environments before a run
  slug: rainforest-qa-manage-environments
  url: https://artifacts.apis.io/rainforest-qa/skills/rainforest-qa-manage-environments.md
- name: Run Rainforest tests and collect results
  slug: rainforest-qa-run-tests
  url: https://artifacts.apis.io/rainforest-qa/skills/rainforest-qa-run-tests.md
slug: rainforest-qa
tags:
- Testing
- QA
- Test Automation
- Software Testing
- CI/CD
- Quality Assurance
- Crowdsourced Testing
- No-Code
- Developer Tools
website: https://www.rainforestqa.com/
---
